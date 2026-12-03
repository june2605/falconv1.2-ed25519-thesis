param(
    [Parameter(Mandatory=$true)][string]$Pdf,
    [Parameter(Mandatory=$true)][string]$Output
)
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$null=[Windows.Storage.StorageFile,Windows.Storage,ContentType=WindowsRuntime]
$null=[Windows.Data.Pdf.PdfDocument,Windows.Data.Pdf,ContentType=WindowsRuntime]
$null=[Windows.Data.Pdf.PdfPageRenderOptions,Windows.Data.Pdf,ContentType=WindowsRuntime]
$null=[Windows.Storage.Streams.InMemoryRandomAccessStream,Windows.Storage.Streams,ContentType=WindowsRuntime]
$null=[Windows.Storage.Streams.DataReader,Windows.Storage.Streams,ContentType=WindowsRuntime]
$null=[Windows.Graphics.Imaging.BitmapEncoder,Windows.Graphics.Imaging,ContentType=WindowsRuntime]
$asTask=[System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object {
    $_.Name -eq 'AsTask' -and $_.IsGenericMethodDefinition -and $_.GetParameters().Count -eq 1 -and
    $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1'
} | Select-Object -First 1
function Receive-WinRt($operation,[type]$type){
    $task=$asTask.MakeGenericMethod(@($type)).Invoke($null,@($operation))
    if(-not $task.Wait(30000)){ throw 'WinRT PDF operation timed out.' }
    return $task.Result
}
function Wait-WinRt($action){
    $method=[System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object {
        $_.Name -eq 'AsTask' -and -not $_.IsGenericMethod -and $_.GetParameters().Count -eq 1 -and
        $_.GetParameters()[0].ParameterType.FullName -eq 'Windows.Foundation.IAsyncAction'
    } | Select-Object -First 1
    $task=$method.Invoke($null,@($action))
    if(-not $task.Wait(30000)){ throw 'WinRT PDF rendering timed out.' }
}
$source=(Resolve-Path -LiteralPath $Pdf).Path
if(Test-Path -LiteralPath $Output){ throw 'Use a new PDF rendering directory.' }
$out=[IO.Directory]::CreateDirectory($Output).FullName
$file=Receive-WinRt ([Windows.Storage.StorageFile]::GetFileFromPathAsync($source)) ([Windows.Storage.StorageFile])
$doc=Receive-WinRt ([Windows.Data.Pdf.PdfDocument]::LoadFromFileAsync($file)) ([Windows.Data.Pdf.PdfDocument])
if($doc.PageCount -lt 1 -or $doc.PageCount -gt 10){ throw 'Unexpected test PDF page count.' }
for($index=0; $index -lt $doc.PageCount; $index++){
    $page=$doc.GetPage([uint32]$index)
    $memory=[Windows.Storage.Streams.InMemoryRandomAccessStream]::new()
    try {
        $opts=[Windows.Data.Pdf.PdfPageRenderOptions]::new()
        $opts.DestinationWidth=960
        $opts.BitmapEncoderId=[Windows.Graphics.Imaging.BitmapEncoder]::PngEncoderId
        Wait-WinRt ($page.RenderToStreamAsync($memory,$opts))
        $reader=[Windows.Storage.Streams.DataReader]::new($memory.GetInputStreamAt(0))
        try {
            $total=[uint32]$memory.Size
            $count=Receive-WinRt ($reader.LoadAsync($total)) ([uint32])
            if($count -ne $total){ throw 'Incomplete rendered page.' }
            $data=[byte[]]::new($count)
            $reader.ReadBytes($data)
            $name='page-{0:D2}.png' -f ($index+1)
            [IO.File]::WriteAllBytes((Join-Path $out $name),$data)
        } finally { $reader.Dispose() }
    } finally { $memory.Dispose(); $page.Dispose() }
}
[PSCustomObject]@{Reader='Windows.Data.Pdf'; Pages=$doc.PageCount} | ConvertTo-Json -Compress

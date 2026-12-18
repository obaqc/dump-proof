param([string]$Matches)
$base = 'C:\Users\knife\Undisclosed Projects\crashing-ltd\src\Minecraft\Protocol\Proof\ida-dump'
$files = @('payloads-14k.json','payloads-40k.json','payloads-8k.json','payloads-mid.json','payloads-small.json')
$want = $Matches -split ','
foreach ($m in $want) {
  $found = $false
  foreach ($f in $files) {
    $data = Get-Content "$base\$f" -Raw | ConvertFrom-Json
    $e = $data | Where-Object { $_.payload -eq $m -or $_.payloadRaw -eq $m } | Select-Object -First 1
    if ($null -eq $e) { continue }
    $found = $true
    Write-Output ("=== " + $m + "  [" + $f + "]  (fn " + $e.fnAddr + " size " + $e.size + ") count=" + $e.strings.Count + " ===")
    $i=0
    foreach ($s in $e.strings) {
      $a = if ($s.addr) { $s.addr } else { '' }
      $i++
      Write-Output ($i.ToString().PadLeft(3) + '  ' + $s.s + '   ' + $a)
    }
    Write-Output ''
    break
  }
  if (-not $found) { Write-Output ("=== " + $m + " : NOT IN PAYLOAD DUMPS ==="); Write-Output '' }
}
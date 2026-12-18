$base = 'C:\Users\knife\Undisclosed Projects\crashing-ltd\src\Minecraft\Protocol\Proof'
$rows = @(Import-Csv "$base\ida-dump\master-catalog.csv" | Sort-Object { [int]$_.id })
$out = New-Object System.Collections.Generic.List[string]

$named   = @($rows | Where-Object { $_.name -ne '' -and $_.name -ne 'null' }).Count
$payload = @($rows | Where-Object { $_.payloadWriteFn -ne '' }).Count
$unnamed = @($rows | Where-Object { $_.name -eq '' -or $_.name -eq 'null' } | ForEach-Object { $_.id })
$noWrite = @($rows | Where-Object { $_.name -ne '' -and $_.name -ne 'null' -and $_.payloadWriteFn -eq '' })

function Cell($s){ if ($null -eq $s) { return '' }; $s = [string]$s; if ($s -eq 'null') { return '' }; return $s }

$out.Add('# Bedrock 26.70 Packet Catalog (Windows, Minecraft.Windows.exe)')
$out.Add('')
$out.Add(('Auto-generated from `master-catalog.csv` (IDA session `a3b56f89`). **' + $rows.Count +
  '** catalogued ids, **' + $named + '** with a name, **' + $payload +
  '** with a located payload serializer. The id column is the client internal numeric packet id and equals the ' +
  'VarUInt id written on the wire (see `../Architecture.md`). id == the `[cereal:packet]` value registered in the ' +
  'binary (directly confirmed for ids 1-4).'))
$out.Add('')
$out.Add('## Columns')
$out.Add('- `id` - wire VarUInt packet id.')
$out.Add('- `hash` - 32-bit per-packet structure hash (schema fingerprint). Wire role INFERRED (validation/metadata).')
$out.Add('- `name` - registered packet name string (pool 0x150816EF3..0x15081882B).')
$out.Add('- `payload` - payload type name if known.')
$out.Add('- `fn` - payload serializer function address (cereal serialize).')
$out.Add('')
$out.Add('## Full catalog')
$out.Add('')
$out.Add('| id | hash | name | payload | fn |')
$out.Add('| --: | ---- | ---- | ---- | ---- |')
foreach ($r in $rows) {
  $id    = [string]$r.id
  $hash  = Cell $r.hash
  $name  = Cell $r.name
  if ($name -eq '') { $name = '*' + $id + ' (unnamed)' }
  $pay   = Cell $r.payloadRaw
  $fn    = Cell $r.payloadWriteFn
  $out.Add(('| ' + $id + ' | ' + $hash + ' | ' + $name + ' | ' + $pay + ' | ' + $fn + ' |'))
}
$out.Add('')
$out.Add('## Unnamed ids (hash present, no name string)')
$out.Add(($unnamed -join ', '))
$out.Add('')
$out.Add('## Named packets with no located payload serializer yet')
$nw = @()
foreach ($r in $noWrite) { $nw += (([string]$r.id) + ' ' + (Cell $r.name)) }
$out.Add(($nw -join '   '))
$out.Add('')
$out.Add('## Descriptions (from binary [cereal:packet_details])')
$out.Add('')
$out.Add('| id | name | description |')
$out.Add('| --: | ---- | ---- |')
foreach ($r in $rows) {
  $d = Cell $r.desc
  if ($d -eq '') { continue }
  $d = ($d -replace "`r",' ') -replace "`n",' '
  $d = ($d -replace '\s+',' ').Trim()
  if ($d.Length -gt 200) { $d = $d.Substring(0,197) + '...' }
  $name = Cell $r.name
  if ($name -eq '') { $name = '*' + $r.id }
  $out.Add(('| ' + $r.id + ' | ' + $name + ' | ' + $d + ' |'))
}
$out.Add('')

$dest = "$base\Packets\README.md"
[System.IO.File]::WriteAllLines($dest, $out)
Write-Output ('wrote ' + $dest + ' lines=' + $out.Count)
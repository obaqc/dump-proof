$base = 'C:\Users\knife\Undisclosed Projects\crashing-ltd\src\Minecraft\Protocol\Proof'
$regs = @()
foreach ($f in 'registrars-0','registrars-1','registrars-2','registrars-3') {
    $regs += (Get-Content "$base\ida-dump\$f.json" -Raw | ConvertFrom-Json)
}
$pays = @()
foreach ($f in 'payloads-14k','payloads-40k','payloads-8k','payloads-mid','payloads-small') {
    $pays += (Get-Content "$base\ida-dump\$f.json" -Raw | ConvertFrom-Json)
}
$pmap = @{}
foreach ($p in $pays) { $pmap[$p.payload] = $p }

$tsv = Import-Csv -Delimiter '|' -Path "$base\ida-packets.tsv" -Header @('name','nameAddr','fns')
$tmap = @{}
foreach ($t in $tsv) { $tmap[$t.name] = $t }

$rows = foreach ($r in $regs) {
    $pm = $pmap[[string]$r.name]
    $tm = $tmap[[string]$r.name]
    $fns = if ($tm) { $tm.fns } else { '' }
    [pscustomobject]@{
        id             = [int]$r.id
        hash           = $r.hash
        name           = [string]$r.name
        nameStrAddr    = if ($tm) { $tm.nameAddr } else { '' }
        registrarFns   = $fns
        payloadRaw     = [string]$r.payload
        payloadStrAddr = if ($pm) { $pm.payloadAddr } else { '' }
        payloadWriteFn = if ($pm) { $pm.fnAddr } else { '' }
        payloadSize    = if ($pm) { $pm.size } else { '' }
        desc           = [string]$r.desc
    }
}
$rows | Sort-Object id | Export-Csv "$base\ida-dump\master-catalog.csv" -NoTypeInformation
Write-Output "rows=$($rows.Count) withPayload=$(@($rows | Where-Object { $_.payloadWriteFn -ne '' }).Count) named=$(@($rows | Where-Object { $_.name -ne '' -and $_.name -ne 'null' }).Count)"
Write-Output '--- login-relevant ---'
$rows | Where-Object { $_.name -match 'Login|Handshake|Response|PlayStatus|Skin|NetworkSettings|ResourcePack|ServerSettings|StartGame' } |
    ForEach-Object { '{0,4} {1,-6} {2,-52} {3,-14} {4}' -f $_.id, $_.hash, $_.name, $_.payloadWriteFn, $_.nameStrAddr }
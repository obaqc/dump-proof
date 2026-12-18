$r = Import-Csv 'C:\Users\knife\Undisclosed Projects\crashing-ltd\src\Minecraft\Protocol\Proof\ida-dump\master-catalog.csv'
$want = 1,2,3,4,5,6,7,8,11,12,94,143,358
foreach ($id in $want) {
    $row = $r | Where-Object { [int]$_.id -eq $id } | Select-Object -First 1
    if ($row) {
        Write-Output ("=== id {0} hash {1} name {2} ===" -f $id, $row.hash, $row.name)
        Write-Output $row.desc
        Write-Output ''
    } else {
        Write-Output ("=== id {0} (absent) ===" -f $id)
    }
}
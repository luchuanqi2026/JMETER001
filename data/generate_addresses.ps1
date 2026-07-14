$shanghaiDistricts = @("黄浦区", "徐汇区", "长宁区", "静安区", "普陀区", "虹口区", "杨浦区", "浦东新区", "闵行区", "宝山区", "嘉定区", "金山区", "松江区", "青浦区", "奉贤区", "崇明区")
$hangzhouDistricts = @("西湖区", "上城区", "下城区", "江干区", "拱墅区", "滨江区", "余杭区", "临安区", "富阳区", "萧山区", "建德市", "桐庐县", "淳安县")
$hefeiDistricts = @("蜀山区", "包河区", "庐阳区", "瑶海区", "政务新区", "滨湖新区", "经开区", "高新区", "新站区", "肥东县", "肥西县", "长丰县", "庐江县")

$streets = @("中山路", "人民路", "解放路", "建设路", "文化路", "胜利路", "朝阳路", "新华路", "幸福路", "团结路", "和平路", "建国路", "民主路", "自由路", "五四路", "红旗路", "青年路", "友谊路", "延安路", "建国西路")
$businesses = @("科技", "商贸", "投资", "实业", "发展", "贸易", "信息", "网络", "电子", "软件", "物流", "金融", "医疗", "教育", "文化", "传媒", "影视", "娱乐", "餐饮", "零售")
$buildings = @("大厦", "中心", "广场", "小区", "花园", "公寓", "酒店", "商场", "写字楼", "楼", "馆", "院", "厅", "城", "府", "苑", "居", "阁", "轩", "坊")

function GenerateAddresses($cityName, $provinceName, $districts, $baseLon, $baseLat, $lonRange, $latRange, $count, $outputFile) {
    $writer = [System.IO.StreamWriter]::new($outputFile, $false, [System.Text.Encoding]::UTF8)
    $writer.WriteLine("province,city,county,address,longitude,latitude")
    
    for ($i = 0; $i -lt $count; $i++) {
        $county = $districts | Get-Random
        $street = $streets | Get-Random
        $num = Get-Random -Minimum 1 -Maximum 9999
        $business = $businesses | Get-Random
        $building = $buildings | Get-Random
        $address = "$street$num号$business$building"
        
        $lonOffset = (Get-Random -Minimum -10000 -Maximum 10000) / 50000 * $lonRange
        $latOffset = (Get-Random -Minimum -10000 -Maximum 10000) / 50000 * $latRange
        
        $longitude = [math]::Round($baseLon + $lonOffset, 6)
        $latitude = [math]::Round($baseLat + $latOffset, 6)
        
        $writer.WriteLine("$provinceName,$cityName,$county,$address,$longitude,$latitude")
        
        if (($i + 1) % 5000 -eq 0) {
            Write-Host "$cityName 已生成 $($i + 1)/$count 条数据"
        }
    }
    
    $writer.Close()
    Write-Host "$cityName 数据生成完成！文件已保存到: $outputFile"
}

$totalRecords = 20000

GenerateAddresses "上海市" "上海市" $shanghaiDistricts 121.4737 31.2304 0.2 0.15 $totalRecords "d:\TraeCN\JMETER\data\shanghai_addresses.csv"
GenerateAddresses "杭州市" "浙江省" $hangzhouDistricts 120.1551 30.2741 0.3 0.25 $totalRecords "d:\TraeCN\JMETER\data\hangzhou_addresses.csv"
GenerateAddresses "合肥市" "安徽省" $hefeiDistricts 117.2272 31.8456 0.3 0.25 $totalRecords "d:\TraeCN\JMETER\data\hefei_addresses.csv"

Write-Host "所有数据生成完成！"

import csv
import random

provinces_cities = {
    "北京市": ["东城区", "西城区", "朝阳区", "海淀区", "丰台区", "石景山区", "通州区", "顺义区", "大兴区", "房山区", "门头沟区", "昌平区", "平谷区", "怀柔区", "密云区", "延庆区"],
    "上海市": ["黄浦区", "徐汇区", "长宁区", "静安区", "普陀区", "虹口区", "杨浦区", "浦东新区", "闵行区", "宝山区", "嘉定区", "金山区", "松江区", "青浦区", "奉贤区", "崇明区"],
    "广东省": ["广州市", "深圳市", "珠海市", "汕头市", "佛山市", "韶关市", "湛江市", "肇庆市", "江门市", "茂名市", "惠州市", "梅州市", "汕尾市", "河源市", "阳江市", "清远市", "东莞市", "中山市", "潮州市", "揭阳市", "云浮市"],
    "江苏省": ["南京市", "无锡市", "徐州市", "常州市", "苏州市", "南通市", "连云港市", "淮安市", "盐城市", "扬州市", "镇江市", "泰州市", "宿迁市"],
    "浙江省": ["杭州市", "宁波市", "温州市", "嘉兴市", "湖州市", "绍兴市", "金华市", "衢州市", "舟山市", "台州市", "丽水市"],
    "安徽省": ["合肥市", "芜湖市", "蚌埠市", "淮南市", "马鞍山市", "淮北市", "铜陵市", "安庆市", "黄山市", "滁州市", "阜阳市", "宿州市", "六安市", "亳州市", "池州市", "宣城市"],
    "四川省": ["成都市", "自贡市", "攀枝花市", "泸州市", "德阳市", "绵阳市", "广元市", "遂宁市", "内江市", "乐山市", "南充市", "眉山市", "宜宾市", "广安市", "达州市", "雅安市", "巴中市", "资阳市"],
    "湖北省": ["武汉市", "黄石市", "十堰市", "宜昌市", "襄阳市", "鄂州市", "荆门市", "孝感市", "荆州市", "黄冈市", "咸宁市", "随州市", "恩施州"],
    "湖南省": ["长沙市", "株洲市", "湘潭市", "衡阳市", "邵阳市", "岳阳市", "常德市", "张家界市", "益阳市", "郴州市", "永州市", "怀化市", "娄底市"],
    "河南省": ["郑州市", "开封市", "洛阳市", "平顶山市", "安阳市", "鹤壁市", "新乡市", "焦作市", "濮阳市", "许昌市", "漯河市", "三门峡市", "南阳市", "商丘市", "信阳市", "周口市", "驻马店市"],
    "山东省": ["济南市", "青岛市", "淄博市", "枣庄市", "东营市", "烟台市", "潍坊市", "济宁市", "泰安市", "威海市", "日照市", "临沂市", "德州市", "聊城市", "滨州市", "菏泽市"],
    "福建省": ["福州市", "厦门市", "莆田市", "三明市", "泉州市", "漳州市", "南平市", "龙岩市", "宁德市"],
    "天津市": ["和平区", "河东区", "河西区", "南开区", "河北区", "红桥区", "东丽区", "西青区", "津南区", "北辰区", "武清区", "宝坻区", "滨海新区", "宁河区", "静海区", "蓟州区"],
    "重庆市": ["万州区", "涪陵区", "渝中区", "大渡口区", "江北区", "沙坪坝区", "九龙坡区", "南岸区", "北碚区", "綦江区", "大足区", "渝北区", "巴南区", "黔江区", "长寿区", "江津区", "合川区", "永川区", "南川区"],
    "辽宁省": ["沈阳市", "大连市", "鞍山市", "抚顺市", "本溪市", "丹东市", "锦州市", "营口市", "阜新市", "辽阳市", "盘锦市", "铁岭市", "朝阳市", "葫芦岛市"],
    "江西省": ["南昌市", "景德镇市", "萍乡市", "九江市", "新余市", "鹰潭市", "赣州市", "吉安市", "宜春市", "抚州市", "上饶市"],
}

streets = ["中山路", "人民路", "解放路", "建设路", "文化路", "胜利路", "朝阳路", "新华路", "幸福路", "团结路", "和平路", "建国路", "民主路", "自由路", "五四路", "红旗路", "青年路", "友谊路", "延安路", "建国西路"]

buildings = ["大厦", "中心", "广场", "小区", "花园", "公寓", "酒店", "商场", "写字楼", "楼", "馆", "院", "厅", "城", "府", "苑", "居", "阁", "轩", "坊"]

businesses = ["科技", "商贸", "投资", "实业", "发展", "贸易", "信息", "网络", "电子", "软件", "物流", "金融", "医疗", "教育", "文化", "传媒", "影视", "娱乐", "餐饮", "零售"]

address_suffixes = ["号", "路", "巷", "街", "弄", "村", "小区", "园区", "大厦", "广场"]

def generate_address(province, city):
    street = random.choice(streets)
    num = random.randint(1, 9999)
    business = random.choice(businesses)
    building = random.choice(buildings)
    address = f"{street}{num}号{business}{building}"
    
    if province == "北京市":
        base_lon, base_lat = 116.4074, 39.9042
        lon_offset = random.uniform(-0.2, 0.2)
        lat_offset = random.uniform(-0.15, 0.15)
    elif province == "上海市":
        base_lon, base_lat = 121.4737, 31.2304
        lon_offset = random.uniform(-0.2, 0.2)
        lat_offset = random.uniform(-0.15, 0.15)
    elif province == "广东省":
        base_lon, base_lat = 113.2644, 23.1291
        lon_offset = random.uniform(-0.5, 0.5)
        lat_offset = random.uniform(-0.4, 0.4)
    elif province == "江苏省":
        base_lon, base_lat = 118.7969, 32.0603
        lon_offset = random.uniform(-0.6, 0.6)
        lat_offset = random.uniform(-0.5, 0.5)
    elif province == "浙江省":
        base_lon, base_lat = 120.1551, 30.2741
        lon_offset = random.uniform(-0.5, 0.5)
        lat_offset = random.uniform(-0.4, 0.4)
    elif province == "安徽省":
        base_lon, base_lat = 117.2272, 31.8456
        lon_offset = random.uniform(-0.6, 0.6)
        lat_offset = random.uniform(-0.5, 0.5)
    elif province == "四川省":
        base_lon, base_lat = 104.0668, 30.5728
        lon_offset = random.uniform(-0.8, 0.8)
        lat_offset = random.uniform(-0.6, 0.6)
    elif province == "湖北省":
        base_lon, base_lat = 114.3055, 30.5928
        lon_offset = random.uniform(-0.6, 0.6)
        lat_offset = random.uniform(-0.5, 0.5)
    elif province == "湖南省":
        base_lon, base_lat = 112.9388, 28.2280
        lon_offset = random.uniform(-0.6, 0.6)
        lat_offset = random.uniform(-0.5, 0.5)
    elif province == "河南省":
        base_lon, base_lat = 113.6295, 34.7466
        lon_offset = random.uniform(-0.7, 0.7)
        lat_offset = random.uniform(-0.5, 0.5)
    elif province == "山东省":
        base_lon, base_lat = 117.1208, 36.6512
        lon_offset = random.uniform(-0.7, 0.7)
        lat_offset = random.uniform(-0.6, 0.6)
    elif province == "福建省":
        base_lon, base_lat = 119.2965, 26.0745
        lon_offset = random.uniform(-0.5, 0.5)
        lat_offset = random.uniform(-0.4, 0.4)
    elif province == "天津市":
        base_lon, base_lat = 117.2008, 39.0842
        lon_offset = random.uniform(-0.15, 0.15)
        lat_offset = random.uniform(-0.1, 0.1)
    elif province == "重庆市":
        base_lon, base_lat = 106.5411, 29.5918
        lon_offset = random.uniform(-0.5, 0.5)
        lat_offset = random.uniform(-0.4, 0.4)
    elif province == "辽宁省":
        base_lon, base_lat = 123.4328, 41.8056
        lon_offset = random.uniform(-0.7, 0.7)
        lat_offset = random.uniform(-0.5, 0.5)
    elif province == "江西省":
        base_lon, base_lat = 115.8595, 28.6828
        lon_offset = random.uniform(-0.5, 0.5)
        lat_offset = random.uniform(-0.4, 0.4)
    else:
        base_lon, base_lat = 116.4074, 39.9042
        lon_offset = random.uniform(-0.3, 0.3)
        lat_offset = random.uniform(-0.2, 0.2)
    
    longitude = round(base_lon + lon_offset, 6)
    latitude = round(base_lat + lat_offset, 6)
    
    return {
        "province": province,
        "city": city,
        "county": random.choice(provinces_cities.get(province, [city])),
        "address": address,
        "longitude": longitude,
        "latitude": latitude
    }

def main():
    total_records = 20000
    output_file = "d:/TraeCN/JMETER/data/addresses.csv"
    
    with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['province', 'city', 'county', 'address', 'longitude', 'latitude']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        
        provinces = list(provinces_cities.keys())
        
        for i in range(total_records):
            province = random.choice(provinces)
            city = random.choice(provinces_cities[province])
            addr = generate_address(province, city)
            writer.writerow(addr)
            
            if (i + 1) % 5000 == 0:
                print(f"已生成 {i + 1}/{total_records} 条数据")
    
    print(f"数据生成完成！文件已保存到: {output_file}")

if __name__ == "__main__":
    main()

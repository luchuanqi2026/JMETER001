import java.io.BufferedWriter;
import java.io.FileOutputStream;
import java.io.OutputStreamWriter;
import java.io.Writer;
import java.util.ArrayList;
import java.util.List;
import java.util.Random;

public class GenerateAddresses {
    
    private static final String[] SHANGHAI_DISTRICTS = {"黄浦区", "徐汇区", "长宁区", "静安区", "普陀区", "虹口区", "杨浦区", "浦东新区", "闵行区", "宝山区", "嘉定区", "金山区", "松江区", "青浦区", "奉贤区", "崇明区"};
    private static final String[] HANGZHOU_DISTRICTS = {"西湖区", "上城区", "下城区", "江干区", "拱墅区", "滨江区", "余杭区", "临安区", "富阳区", "萧山区", "建德市", "桐庐县", "淳安县"};
    private static final String[] HEFEI_DISTRICTS = {"蜀山区", "包河区", "庐阳区", "瑶海区", "政务新区", "滨湖新区", "经开区", "高新区", "新站区", "肥东县", "肥西县", "长丰县", "庐江县"};
    
    private static final String[] STREETS = {"中山路", "人民路", "解放路", "建设路", "文化路", "胜利路", "朝阳路", "新华路", "幸福路", "团结路", "和平路", "建国路", "民主路", "自由路", "五四路", "红旗路", "青年路", "友谊路", "延安路", "建国西路"};
    private static final String[] BUSINESSES = {"科技", "商贸", "投资", "实业", "发展", "贸易", "信息", "网络", "电子", "软件", "物流", "金融", "医疗", "教育", "文化", "传媒", "影视", "娱乐", "餐饮", "零售"};
    private static final String[] BUILDINGS = {"大厦", "中心", "广场", "小区", "花园", "公寓", "酒店", "商场", "写字楼", "楼", "馆", "院", "厅", "城", "府", "苑", "居", "阁", "轩", "坊"};
    
    private static final Random random = new Random();
    
    public static void main(String[] args) throws Exception {
        int totalRecords = 20000;
        
        generateAddresses("上海市", "上海市", SHANGHAI_DISTRICTS, 121.4737, 31.2304, 0.2, 0.15, totalRecords, "d:/TraeCN/JMETER/data/shanghai_addresses.csv");
        generateAddresses("杭州市", "浙江省", HANGZHOU_DISTRICTS, 120.1551, 30.2741, 0.3, 0.25, totalRecords, "d:/TraeCN/JMETER/data/hangzhou_addresses.csv");
        generateAddresses("合肥市", "安徽省", HEFEI_DISTRICTS, 117.2272, 31.8456, 0.3, 0.25, totalRecords, "d:/TraeCN/JMETER/data/hefei_addresses.csv");
        
        System.out.println("所有数据生成完成！");
    }
    
    private static void generateAddresses(String city, String province, String[] districts, double baseLon, double baseLat, double lonRange, double latRange, int count, String outputFile) throws Exception {
        try (Writer writer = new BufferedWriter(new OutputStreamWriter(new FileOutputStream(outputFile), "UTF-8"))) {
            writer.write("province,city,county,address,longitude,latitude\n");
            
            for (int i = 0; i < count; i++) {
                String district = districts[random.nextInt(districts.length)];
                String street = STREETS[random.nextInt(STREETS.length)];
                int num = random.nextInt(9999) + 1;
                String business = BUSINESSES[random.nextInt(BUSINESSES.length)];
                String building = BUILDINGS[random.nextInt(BUILDINGS.length)];
                String address = street + num + "号" + business + building;
                
                double lonOffset = (random.nextDouble() * 2 - 1) * lonRange;
                double latOffset = (random.nextDouble() * 2 - 1) * latRange;
                
                double longitude = Math.round((baseLon + lonOffset) * 1000000) / 1000000.0;
                double latitude = Math.round((baseLat + latOffset) * 1000000) / 1000000.0;
                
                writer.write(province + "," + city + "," + district + "," + address + "," + longitude + "," + latitude + "\n");
                
                if ((i + 1) % 5000 == 0) {
                    System.out.println(city + " 已生成 " + (i + 1) + "/" + count + " 条数据");
                }
            }
        }
        
        System.out.println(city + " 数据生成完成！文件已保存到: " + outputFile);
    }
}

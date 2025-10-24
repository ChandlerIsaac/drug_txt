from lxml import etree
import csv
import os
from tqdm import tqdm  # 导入tqdm库

def extract_drug_info_to_csv(xml_path, output_csv):
    # 解析XML文件
    tree = etree.parse(xml_path)
    root = tree.getroot()
    ns = {"drugbank": "http://www.drugbank.ca"}  # 命名空间别名

    # 获取所有药物节点
    drug_elements = root.findall('drugbank:drug', namespaces=ns)
    total = len(drug_elements)
    print(f"共找到 {total} 个药物，开始提取信息...")

    # 定义要提取的6个属性（标签名）
    attributes = [
        'description',
        'indication',
        'pharmacodynamics',
        'mechanism-of-action',
        'protein-binding',
        'metabolism'
    ] 

    # # 定义要提取的3个属性（标签名）
    # attributes = [

    #     'indication',
    #     'pharmacodynamics',
    #     'mechanism-of-action'


    # ]


    

    # 写入CSV文件
    with open(output_csv, 'w', newline='', encoding='utf-8') as f:
        fieldnames = ['id'] + attributes
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        # 使用tqdm创建进度条（遍历药物时显示）
        for drug in tqdm(drug_elements, total=total, desc="处理进度"):
            # 提取主ID
            primary_id_elem = drug.find('drugbank:drugbank-id[@primary="true"]', namespaces=ns)
            primary_id = primary_id_elem.text if primary_id_elem is not None else "未知ID"

            # 提取6个属性
            drug_data = {'id': primary_id}
            for attr in attributes:
                elem = drug.find(f'drugbank:{attr}', namespaces=ns)
                drug_data[attr] = elem.text.strip() if (elem is not None and elem.text) else ''

            # 写入CSV
            writer.writerow(drug_data)

    print(f"\n所有药物信息已保存至：{os.path.abspath(output_csv)}")

if __name__ == "__main__":
    xml_file_path = '../full database.xml'  # 你的XML路径
    output_csv_path = 'drug_info_with_progress.csv'  # 输出CSV路径
    extract_drug_info_to_csv(xml_file_path, output_csv_path)
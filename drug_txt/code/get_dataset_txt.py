import csv
import os
from lxml import etree
from tqdm import tqdm

def extract_drug_info_to_csv(xml_path, output_csv, attributes):
    """从XML提取指定属性的药物信息到CSV"""
    # 解析XML文件
    tree = etree.parse(xml_path)
    root = tree.getroot()
    ns = {"drugbank": "http://www.drugbank.ca"}  # 命名空间别名

    # 获取所有药物节点
    drug_elements = root.findall('drugbank:drug', namespaces=ns)
    total = len(drug_elements)
    print(f"共找到 {total} 个药物，开始提取信息...")

    # 写入CSV文件
    with open(output_csv, 'w', newline='', encoding='utf-8') as f:
        fieldnames = ['id'] + attributes
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        # 使用tqdm创建进度条
        for drug in tqdm(drug_elements, total=total, desc="提取进度"):
            # 提取主ID
            primary_id_elem = drug.find('drugbank:drugbank-id[@primary="true"]', namespaces=ns)
            primary_id = primary_id_elem.text if primary_id_elem is not None else "未知ID"

            # 提取指定属性
            drug_data = {'id': primary_id}
            for attr in attributes:
                elem = drug.find(f'drugbank:{attr}', namespaces=ns)
                drug_data[attr] = elem.text.strip() if (elem is not None and elem.text) else ''

            writer.writerow(drug_data)

    print(f"药物属性提取完成：{os.path.abspath(output_csv)}")
    return output_csv

def merge_drug_info(input_csv, output_csv, attr_mapping):
    """合并指定列信息到新列，生成两列新CSV"""
    if not os.path.exists(input_csv):
        print(f"错误：输入文件 {input_csv} 不存在！")
        return

    with open(input_csv, 'r', encoding='utf-8') as infile, \
         open(output_csv, 'w', newline='', encoding='utf-8') as outfile:
        
        reader = csv.DictReader(infile)
        writer = csv.writer(outfile)
        writer.writerow(['id', 'comprehensive_info'])
        
        total_rows = sum(1 for _ in reader)
        infile.seek(0)
        next(reader)
        
        for row in tqdm(reader, total=total_rows-1, desc="合并进度"):
            drug_id = row['id']
            comprehensive_info = []
            
            for csv_col, display_name in attr_mapping:
                value = row.get(csv_col, '').strip()
                if value:
                    cleaned_value = value.replace('\n', ' ').replace('  ', ' ')
                    comprehensive_info.append(f"{display_name}：{cleaned_value}")
            
            merged_info = '\n'.join(comprehensive_info)
            writer.writerow([drug_id, merged_info])

    print(f"描述合并完成：{os.path.abspath(output_csv)}")
    return output_csv

def main(xml_path, extract_prefix, merge_prefix, attributes, attr_mapping):
    """
    主函数：完整处理流程
    :param xml_path: DrugBank XML文件路径
    :param extract_prefix: 提取文件前缀（如'drug_info'）
    :param merge_prefix: 合并文件前缀（如'drug_txt'）
    :param attributes: 需要从XML提取的属性列表
    :param attr_mapping: 属性映射列表
    """
    # 计算属性数量，用于文件名
    attr_count = len(attributes)
    
    # 生成带属性数量的文件名
    extract_csv = f"{extract_prefix}_{attr_count}.csv"
    merge_csv = f"{merge_prefix}_{attr_count}.csv"
    
    # 步骤1：从XML提取属性生成中间CSV
    extract_drug_info_to_csv(xml_path, extract_csv, attributes)
    # 步骤2：合并属性生成最终描述CSV
    merge_drug_info(extract_csv, merge_csv, attr_mapping)

if __name__ == "__main__":
    # 配置参数（可根据需求修改）
    XML_PATH = '../full database.xml'  # DrugBank XML文件路径
    EXTRACT_PREFIX = "drug_info"  # 提取文件前缀
    MERGE_PREFIX = "drug_txt"     # 合并文件前缀
    
    # 要从XML提取的属性列表（数量会自动反映在文件名中）
    ATTRIBUTES = [
        'indication',
        'pharmacodynamics',
        'mechanism-of-action'
        # 示例：添加更多属性会自动更新文件名（如添加后数量为5，文件会变成drug_info_5.csv）
        # 'description',
        # 'protein-binding'
    ]
    
    # 属性映射（需与ATTRIBUTES对应）
    ATTR_MAPPING = [
        ("indication", "Indication"),
        ("pharmacodynamics", "Pharmacodynamics"),
        ("mechanism-of-action", "Mechanism of Action")
        # 新增属性需对应添加映射
        # ("description", "Description"),
        # ("protein-binding", "Protein Binding")
    ]
    
    # 执行完整流程
    main(XML_PATH, EXTRACT_PREFIX, MERGE_PREFIX, ATTRIBUTES, ATTR_MAPPING)
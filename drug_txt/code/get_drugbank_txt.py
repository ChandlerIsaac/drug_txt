import csv
import os
from tqdm import tqdm

def merge_drug_data(dataset_csv, drug_txt_csv, output_csv):
    """
    关联数据集文件和drug_txt.csv，添加对应的药物描述
    :param dataset_csv: 包含drug_id和smiles的数据集文件路径
    :param drug_txt_csv: 药物描述文件路径（drug_txt.csv）
    :param output_csv: 输出新CSV文件的路径
    """
    # 步骤1：读取drug_txt.csv，构建drug_id到描述的映射字典
    drug_desc_map = {}
    if not os.path.exists(drug_txt_csv):
        print(f"错误：药物描述文件 {drug_txt_csv} 不存在！")
        return

    print("正在读取药物描述文件...")
    with open(drug_txt_csv, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        # 验证drug_txt.csv的列名（假设列名为'id'和'comprehensive_info'，若不同需修改）
        required_cols = {'id', 'comprehensive_info'}
        if not required_cols.issubset(reader.fieldnames):
            print(f"错误：drug_txt.csv 缺少必要列！需包含 {required_cols}")
            return

        for row in tqdm(reader, desc="读取描述数据"):
            drug_id = row['id'].strip()
            desc = row['comprehensive_info'].strip()
            if drug_id:  # 只存储非空的drug_id
                drug_desc_map[drug_id] = desc

    # 步骤2：读取数据集文件，关联描述并生成新文件
    if not os.path.exists(dataset_csv):
        print(f"错误：数据集文件 {dataset_csv} 不存在！")
        return

    print("\n正在关联数据并生成新文件...")
    with open(dataset_csv, 'r', encoding='utf-8') as infile, \
         open(output_csv, 'w', newline='', encoding='utf-8') as outfile:
        
        reader = csv.DictReader(infile)
        # 验证数据集文件的列名（假设列名为'drug_id'和'smiles'，若不同需修改）
        required_dataset_cols = {'drug_id', 'smiles'}
        if not required_dataset_cols.issubset(reader.fieldnames):
            print(f"错误：数据集文件缺少必要列！需包含 {required_dataset_cols}")
            return

        # 定义新CSV的表头（原有列 + 新增的描述列）
        new_fieldnames = reader.fieldnames + ['drug_description']
        writer = csv.DictWriter(outfile, fieldnames=new_fieldnames)
        writer.writeheader()

        # 遍历数据集，添加描述
        total_rows = sum(1 for _ in reader)
        infile.seek(0)  # 重置文件指针
        next(reader)    # 跳过表头

        for row in tqdm(reader, total=total_rows-1, desc="关联数据"):
            dataset_drug_id = row['drug_id'].strip()
            # 根据drug_id获取描述，未找到则为空字符串
            row['drug_description'] = drug_desc_map.get(dataset_drug_id, '')
            writer.writerow(row)

    print(f"\n新文件已生成：{os.path.abspath(output_csv)}")

if __name__ == "__main__":
    # 请根据实际文件路径修改以下变量
    dataset = "drugbank"
    DATASET_CSV = f"../dataset/{dataset}_drug_smiles.csv"       # 包含drug_id和smiles的数据集文件
    DRUG_TXT_CSV = f"drug_txt3.csv"     # 药物描述文件
    OUTPUT_CSV = f"../txt/{dataset}_txt3.csv"  # 输出文件

    # 执行关联操作
    merge_drug_data(DATASET_CSV, DRUG_TXT_CSV, OUTPUT_CSV)
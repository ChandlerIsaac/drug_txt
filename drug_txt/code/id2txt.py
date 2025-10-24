import csv
import os
from tqdm import tqdm

def merge_drug_info(input_csv, output_csv):
    """
    读取原始CSV，合并2-7列信息到新列，生成两列新CSV
    :param input_csv: 输入CSV路径（原drug_info_with_progress.csv）
    :param output_csv: 输出CSV路径
    """
    # 定义属性名称与原CSV列名的映射（用于格式化输出）
    attr_mapping = [
        ("indication", "Indication"),
        # ("description", "Description"),
        ("pharmacodynamics", "Pharmacodynamics"),
        ("mechanism-of-action", "Mechanism of Action"),
        # ("protein-binding", "Protein Binding"),
        # ("metabolism", "Metabolism")
    ]

    # 检查输入文件是否存在
    if not os.path.exists(input_csv):
        print(f"错误：输入文件 {input_csv} 不存在！")
        return

    # 读取原始CSV并处理
    with open(input_csv, 'r', encoding='utf-8') as infile, \
         open(output_csv, 'w', newline='', encoding='utf-8') as outfile:
        
        reader = csv.DictReader(infile)
        writer = csv.writer(outfile)
        
        # 写入新CSV表头
        writer.writerow(['id', 'comprehensive_info'])
        
        # 获取总行数用于进度条
        total_rows = sum(1 for _ in reader)
        infile.seek(0)  # 重置文件指针到开头
        next(reader)    # 跳过表头
        
        # 使用进度条遍历处理每一行
        for row in tqdm(reader, total=total_rows-1, desc="处理进度"):
            drug_id = row['id']
            comprehensive_info = []
            
            # 遍历每个属性，非空则格式化添加
            for csv_col, display_name in attr_mapping:
                value = row.get(csv_col, '').strip()
                if value:  # 仅保留非空属性
                    # 先处理换行符和多余空格，再进行格式化（修复f-string反斜杠错误）
                    cleaned_value = value.replace('\n', ' ').replace('  ', ' ')
                    formatted_value = f"{display_name}：{cleaned_value}"
                    comprehensive_info.append(formatted_value)
            
            # 合并所有非空属性（用换行符分隔，CSV中会自动处理为单元格内换行）
            merged_info = '\n'.join(comprehensive_info)
            
            # 写入新行
            writer.writerow([drug_id, merged_info])

    print(f"\n新CSV文件已生成：{os.path.abspath(output_csv)}")

if __name__ == "__main__":
    # 输入输出文件路径（可根据实际情况修改）
    INPUT_CSV = "drug_info_with_progress3.csv"
    OUTPUT_CSV = "drug_txt3.csv"
    
    # 执行合并操作
    merge_drug_info(INPUT_CSV, OUTPUT_CSV)
from lxml import etree  # 替换标准库的导入

# 解析XML文件（lxml的etree.parse用法与标准库类似，但性能更好）
tree = etree.parse('../full database.xml')
root = tree.getroot()

# 打印根节点信息（与标准库一致）
print(f"Root tag: {root.tag}")

# 关键：处理命名空间（DrugBank XML的根节点有默认命名空间http://www.drugbank.ca）
ns = {"drugbank": "http://www.drugbank.ca"}  # 定义命名空间别名

# 查找第一个drug节点（使用lxml的find方法，需通过命名空间别名定位）
# 注意：标准库中直接写'drug'可能因忽略命名空间而失败，lxml更严格
drug_element = root.find('drugbank:drug', namespaces=ns)


# 打印drug节点信息
# for child in drug_element:
#     print(f"Child tag: {child.tag}")

# 打印所有的drug节点到列表中
drug_elements = root.findall('drugbank:drug', namespaces=ns)



drug_list = []
for drug in drug_elements:
    if drug is not None:
        # 查找当前drug下的主ID标签（带primary="true"属性）
        primary_id = drug.find('drugbank:drugbank-id[@primary="true"]', namespaces=ns)
        if primary_id is not None:
            drug_list.append(primary_id.text)
# print(drug_list)
print(f"所有drug数量: {len(drug_list)}")




# 0.打印DBid
id = drug_element.find('drugbank:drugbank-id', namespaces=ns)
print(f"DB_id: {id.text if id is not None else 'Not found'}")

# 1.description

description = drug_element.find('drugbank:description', namespaces=ns)
print(f"1. Description: {description.text if description is not None else 'Not found'}")

#2.indication
indication = drug_element.find('drugbank:indication', namespaces=ns)
print(f"2. Indication: {indication.text if indication is not None else 'Not found'}")


# 3.pharmacodynamics
pharmacodynamics = drug_element.find('drugbank:pharmacodynamics', namespaces=ns)
print(f"3. Pharmacodynamics: {pharmacodynamics.text if pharmacodynamics is not None else 'Not found'}")

# 4.mechanism-of-action
mechanism_of_action = drug_element.find('drugbank:mechanism-of-action', namespaces=ns)
print(f"4. Mechanism of Action: {mechanism_of_action.text if mechanism_of_action is not None else 'Not found'}")

# 5.protein-binding
protein_binding = drug_element.find('drugbank:protein-binding', namespaces=ns)
print(f"5. Protein Binding: {protein_binding.text if protein_binding is not None else 'Not found'}")

# 6.metabolism
metabolism = drug_element.find('drugbank:metabolism', namespaces=ns)
print(f"6. Metabolism: {metabolism.text if metabolism is not None else 'Not found'}")

"""
Class definition related to files

Summary:
1.Master parent class and kid class
2.How to read data is the most important in this current file, especially for normal file and json file
3.Master functions like readlines() return a list with String datatype element, strip(), split() return a list and append() can accept object instances
4.Understand the function of __name == '__main__':
"""
from data_define import Record
import json

# Design an abstract for the top-level design
# Parent class
class FileReader:

    def read_data(self) -> list[Record]:
        "Read data from file, converting each piece of data into a record object. Encapsulate them inside a list."
        "读取文件的数据, 读到的每一条数据都转换为Record对象, 将它们都封装到list内返回即可"
        pass

# Kid class
class TextFileReader(FileReader):

    def __init__(self, path): # Using constractor assigns value to attributes
        self.path = path # File path

    # Override: Implement abstract methods from parent class
    def read_data(self) -> list[Record]:
        f = open(self.path, 'r', encoding='UTF-8')

        record_list: list[Record] = []
        # 🌟 record_list = []
        for line in f.readlines(): # readlines() returns a list and the datatype of every element is String
            # line = "2011-01-01, 4b34218c-9f37-4e66-b33e-327ecd5fb897, 1689, 湖南省\n"
            line = line.strip() # Because readlines() generates \n at the end of each line. strip() can delete the \n at the end of each line(删除每一行末尾的\n)
            # "2011-01-01, 4b34218c-9f37-4e66-b33e-327ecd5fb897, 1689, 湖南省"
            data_list = line.split(",") # split() returns a list ["x", "y", "z"]
            # ["2011-01-01", "4b34218c-9f37-4e66-b33e-327ecd5fb897", "1689§, "湖南省"]
            record = Record(data_list[0], data_list[1], int(data_list[2]), data_list[3]) # 🌟The data type of Record is not a list, but an object (instance) of the Record class.(record 的数据类型不是 list，而是 Record 类的对象（实例）)
            # print(f"type(record): {type(record)}") <class 'data_define.Record'>
            record_list.append(record) # 🌟append can accept object instances. record_list = [Record(...),Record(...),Record(...),...]

        f.close()
        return record_list # record_list = [Record(...),Record(...),Record(...),...]

# Kid class
class JsonFileReader(FileReader):

    def __init__(self, path):
        self.path = path # File path

    def read_data(self) -> list[Record]:
        f = open(self.path, 'r', encoding='UTF-8')

        record_list: list[Record] = []
        for line in f.readlines():
            # Why here we don't need line = line.strip()? Because the data type is JSON and we just need use json.loads() to transfer the data.
            data_dict = json.loads(line) # json -> dict
            record = Record(data_dict["date"], data_dict["order_id"], int(data_dict["money"]), data_dict["province"]) # 🌟record 的数据类型不是 list，而是 Record 类的对象（实例）
            record_list.append(record) # 🌟append can accept object instances. record_list = [Record(...),Record(...),Record(...),...]

        f.close()
        return record_list # record_list = [Record(...),Record(...),Record(...),...]


# __name == '__main__': The following code will execute only when this file is "run directly."
# 只有当这个文件被“直接运行”时，下面的代码才会执行。
if __name__ == '__main__':
    text_file_reader = TextFileReader('/Users/serafinayu/PycharmProjects/sql/sales_data_01.2011.txt') # Create an object instance of file
    list1 = text_file_reader.read_data() # self-made function read_data()

    json_file_reader = JsonFileReader('/Users/serafinayu/PycharmProjects/sql/sales_data_JASON_02.2011.txt') # Create an object instance of JSON
    list2 = json_file_reader.read_data() # self-made function read_data()

    for l in list1:
        print(l) # Each print() will naturally create a newline. The str function will be called.

    for l in list2:
        print(l)
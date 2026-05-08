"""
Class of Data Definition

Summary:
1.It would be recommended that data can be written in the constractor, because it is brief and simple
2.Understand well the meaning and functionality of "__str__():"
"""

# 1.Design a class to encapsulate data (封装数据对象)
# Record the data information
class Record:
    """
    date = None
    order_id = None
    money = None
    province = None
    It will not be recommended because the constructor can do the same work.
    """

    def __init__(self, date, order_id, money, province):
        self.date = date            # Order date
        self.order_id = order_id    # Order ID
        self.money = money          # Order amount
        self.province = province    # Sale province

    # If we don't use the magic method and we'll have the address of object: <data_define.Record object at 0x7fb43068e250>
    """
    (1)Why write f"{}, {}..."
    `__str__()` is a special method (magic method) that defines the string representation of an object when it is printed or displayed.
    `__str__()` 是一个特殊方法（魔法方法），用于定义对象在打印或显示时的字符串表示形式。
    
    (2)What's the function of __str__()?
    The purpose of __str__() is to return a string that represents the object. 
    __str__() 的作用是：返回一个字符串，用来表示这个对象
    Analogy:
    Define "what an object should look like when you convert it into a string."
    定义“当你把对象变成字符串时，它应该长什么样”
    Example:
    class Order:
        def __str__(self):
            return "This is an order"
    o = Order()
    s = str(o) 
    print(s)  
    
    (3)Difference between __str__() and print()
    __str__(): generate string
    print(): print to screen    
    """
    def __str__(self):
        return f"{self.date}, {self.order_id}, {self.money}, {self.province}" # string

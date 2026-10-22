class MyInfo:
    def __init__(self, name, age, address):
        self.name = name
        self.__age = age        
        self.__address = address
        
    def get_info(self):
        return f"ასაკი: {self.__age}, მისამართი: {self.__address}"

user = MyInfo("გიორგი", 25, "თბილისი")

print(user._MyInfo__age, user._MyInfo__address)
print(user.get_info())
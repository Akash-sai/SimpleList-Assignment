class SimpleList:
    def __init__(self):
        self.__items = []
        
    # add(item)
    def add(self,item):
        self.__items.append(item)
        
    # remove(item)
    def remove(self,item):
        if item in self.__items:
            self.__items.remove(item)
        else:
            raise ValueError("Item not found")

    # find(item) 
    def find(self,item):
        if item in self.__items:
            return self.__items.index(item)
        return -1
        
    # Get slice
    def get_slice(self,start,end):
        return self.__items[start:end]

    # Reverse
    def reverse(self):
        self.__items.reverse()

    # To List
    def to_list(self):
        return self.__items.copy()

obj = SimpleList()
obj.add(10)
obj.add(20)
obj.add(30)
print("Original List:", obj.to_list())

obj.remove(10)
print("List after removing 10: ",obj.to_list())

idx = obj.find(30)
print("Index of 30: ",idx)

slice = obj.get_slice(0,2)
print("Slice from index 0 to 2:",slice)

obj.reverse()
print("List after reversed:",obj.to_list())

copy = obj.to_list()
print("copy list:",copy)

    
        
    
class Node:
    def __init__ (self, data):
        self.data=data
        self.next=None

class linked_list:
    def __init__(self):
        self.head=None
        self.size=0

    def is_empty(self):
        return self.head is None

#inserting at the beginning of the list
    def begin_with(self, data):
        newdata=Node(data)
        newdata.next=self.head
        self.head=newdata
        self.size +=1

#inserting at the end of the list
    def end_with(self, data):
        newdata=Node(data)

        if self.is_empty:
            self.head=newdata
        else:
            newnode=self.head
            while newnode.next is not None:
                newnode=newnode.next
            newnode.next=newdata
            newdata.next=None
        self.size +=1   

    def delete_byvalue(self, value, data):
        if self.is_empty:
            print("We cant perform such operation in your list") 
            return False
        
        if self.head.data == value:
            self.head = self.head.next
            self.size -= 1
            return True
        
      #  curent=self.head
      #  while curent.next is not None:
      #      if curent.next

     


    def list_elements(self):
        current=self.head
        print("###########THERE***WE**GO##########")
        print("******Below is Your Linked list****")
        print("HEAD", end="->")
        while current is not None:
              print(f"[{current.data}]", end="->")
              current=current.next
        print("END")
        print(f"The size is now: {self.size}")
my_list=linked_list()
my_list.begin_with("CoICT")
my_list.begin_with("CoACT")
my_list.begin_with("CET")
my_list.list_elements()
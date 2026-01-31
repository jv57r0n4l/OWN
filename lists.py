class Node:
    def __init__ (self, data):
        self.data=data
        self.next=None


class linkedlist:
    def __init__ (self):
        self.head=None
        self.size=0
     
    #cheking the list data presents 
    def is_empty(self):
        return self.head is None
    
    #insert at the beginning
    def insert_at_begining(self, data):
        newnode=Node(data)
        newnode.next=self.head
        self.head=newnode
        self.size +=1

    #insert at the end
    def insert_at_end(self, data):
        newnode=Node(data)

        if self.is_empty:
            self.head=newnode
        else:
            curent=self.head
            while curent.next is not None:
                curent=curent.next
            curent.next=newnode
            newnode.next=None
        self.size +=1            



class Node :
  def __init__(self,data):
    self.data = data 
    self.next = None

class SLL():
  def __init__(self):
    self.head = None 

  def append(self,newnode):
    if self.head is None :#if list is empty
      self.head = newnode
      return
    else : # to last node
      temp = self.head
      while temp.next != None:
        temp = temp.next 
      temp.next = newnode

  def insert(self,newnode,pos):
    if p<0:
      return
    else:
      temp = self.head 
      if pos == 1:
        newnode.next = self.head
        self.head = newnode
      else:
        p=1
        while p < pos-1 and temp != None:
          temp = temp.next
          p += 1
        newnode.next = temp.next
        temp.next = newnode

  def delete(self,value): 

    if self.head == None: #if list is empty
      print("linked list is empty ...")
      return

    if self.head.data == value : #if value we want to delete is first value 
      self.head = self.head.next 
      return

    temp = self.head
    while temp.next.next != None : #to delete last node 
      temp = temp.next 
    temp.next = None

  def delete_specific(self , pos): # to delete node from specific position 
    temp = self.head 
    for i in range (pos-1):
      temp = temp.next 
    temp.next = temp.next.next 

  def search(self,key):
    temp = self.head 
    pos = 1
    while temp is not None:
      if temp.data == key:
        print("key found at position {pos}")
        return pos
      temp = temp.next
      pos += 1

    print(f"Value {key} not found in the list.")

  def print_list(self):
        if self.head is None:
            print("List is empty.")
            return

        temp = self.head
        while temp is not None:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")


# --- Testing all operations & edge cases ---
sll = SLL()
sll.delete(10)                  # Edge case: delete on empty list
sll.insert(Node(99), 5)         # Edge case: out-of-bounds insert

for val in [10, 20, 30, 40, 50, 60]:
    sll.append(Node(val))

print("Initial List:")
sll.print_list()

sll.insert(Node(5), 1)          # Insert at head
sll.insert(Node(25), 4)         # Insert in middle
sll.print_list()

sll.search(25)
sll.search(999)


sll.delete(5)                   # Delete head
sll.delete(25)                  # Delete middle
sll.delete(999)                 # Value not found
sll.print_list()

print("After deleting specific nodes:")
sll.delete_specific()
sll.print_list()


sll.print_list()
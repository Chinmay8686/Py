#Stack - Railway Ticket Booking 
# LIFO behaviour: the most recently booked ticket is cancelled first. Operations: push, display, pop (cancel), search, count. 
# Approach 
# •Book = push (append) - O(1). 
# • Cancel = pop from top, the latest booking is removed first - O(1). 
# • Display shows the stack from top to bottom. 
# • Search is a linear scan - O(n); count = number of elements.

class TicketStack:    
    def __init__(self):        
        self.stack = []    
        
    def book(self, tid):        
        self.stack.append(tid)            
        
          # push   
    def display(self):       
         if not self.stack:         
               print("No tickets booked.")         
               return     
         print("Booked tickets (top to bottom):", self.stack[::-1]) 

    def cancel(self):        
        if not self.stack:           
             print("No tickets to cancel.")           
             return None       
        tid = self.stack.pop()              # pop  
        print("Cancelled ticket ID:", tid)        
        return tid    
    def search(self, tid):       
         return tid in self.stack    
    
    def count(self):        
         return len(self.stack) 
    
    # ---- Demo ---
t = TicketStack() 
for tid in (1001, 1002, 1003, 1004):    
    t.book(tid) 
t.display() 
print("Total booked:", t.count()) 
t.cancel() 
t.display() 
print("Search 1002:", "Found" if t.search(1002) else "Not found") 
print("Search 1004:", "Found" if t.search(1004) else "Not found")
print("Total booked:", t.count())
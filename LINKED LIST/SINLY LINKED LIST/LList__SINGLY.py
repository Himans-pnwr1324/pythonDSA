class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    ######################   INSERTION  OPERATION  IN  LINKED  LIST  ############################

    def insertAtBegin(self,new_data):
        new_node = Node(new_data)  #1
        new_node.next = self.head  #2
        self.head = new_node       #3

    def printLL(self):
        temp = self.head

        while temp:
            # print(temp.data) # will print in drop down list
            print(str(temp.data), end = " " ) # in one line all data prints
            temp = temp.next
        print()

    def insertAtMid(self,new_data,position): # let position = 4
        new_node = Node(new_data)

        if self.head is None:
            self.head = new_node
            return

        p = self.head
        count = 1
        while p.next is not None and count < position - 1:
            p = p.next
            count += 1

        print('P pointer is now pointing to that place where count value = ',count,'and new node position (count = position- 1) = ',position)
        new_node.next = p.next
        p.next = new_node


    def insertAtEnd(self,new_data):
        new_node = Node(new_data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next is not None:
            temp = temp.next
        # Once you reach to none or last node add new node their because a temp or new node is already created their with data and none
        # only connect it. now you are at last node which temp pointing ---->>> temp->mext = new_node
        temp.next = new_node

    ######################    DELETION  OPERATION  IN  LINKED  LIST  #########################

    def deletefirst(self):
        if self.head is None:
            print("List is already empty!")
            return

        # Delete first node while self.head is first and self.head.next is second node
        self.head = self.head.next



    def deleteLast(self):
        if self.head is None:
            return

        # if only one node in list
        if self.head.next is None:
            print(f"Deleting 1st Node Data = {self.head.data} from the end.")
            self.head = None
            return

        # if list is full of nodes
        slow = None
        fast = self.head

        while fast.next is not None:
            slow = fast
            fast = fast.next

        # last node is deleted by second last node next is null or none
        slow.next = None


    def deleteAnyNode(self,position):
        p = self.head
        count = 1

        while p.next is not None and count < position - 1:
            p = p.next
            count += 1

#for example if 5 nodes and pos = 4 then pos - 1 = 3 and count < pos - 1 =>>> 3 < 3  false means ---->>>>>> p and count on same Node
        # delete the p -> next node by pointing p -> next to its next
        p.next = p.next.next


if __name__ == "__main__":
    llist = LinkedList()
    llist.insertAtBegin(10)
    llist.insertAtBegin(20)
    llist.insertAtBegin(30)
    llist.insertAtBegin(40)
    llist.insertAtBegin(50)

    llist.insertAtMid(0,4)

    llist.insertAtEnd(100)

    llist.printLL()

    # Deleting
    print()
    llist.deletefirst()
    llist.printLL()

    llist.deleteLast()
    llist.printLL()

    llist.deleteAnyNode(4)
    llist.printLL()

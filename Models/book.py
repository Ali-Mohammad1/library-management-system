from dataclasses import dataclass

@dataclass
class Book():
   
    title : str
    author : str
    price : int
    quantity : int

    def __post_init__(self):

        if not isinstance(self.title, str) or not isinstance(self.author, str):
            raise TypeError("Title and author must be text.")

        self.title = self.title.strip()
        self.author = self.author.strip()
        
        if not self.title or not self.author:
            raise ValueError("Title and author are required")

        if type(self.price) is not int or type(self.quantity) is not int:
            raise TypeError("Price and quantity must be whole numbers.")
        
        if self.quantity < 0 or self.price < 0 :
            raise ValueError("Price and quantity cannot be negative.")

    
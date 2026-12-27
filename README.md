# Campus-Library-Manager


Why is LibraryItem abstract, and what happens if DVD forgets to write late_fee()?

LibraryItem is abstract because as it provides common properties and methods for all library items.The late_fee() method is a abstract using @abstractmethod decorator, it imposes rule to that every childclass who inherits must implement it if not it(DVD) raises TypeError: Can't instantiate abstract class DVD without an implementation for abstract method 'late_fee'

What happens when you read item.__available from outside the class, and why do we use is_available() instead?

if we try to access __available varaible which is private,it will throw an Attribute error if we try to access outside the class. we use is_available() as this  method checks wether item is available or not without directly accessing private variable


What is the difference between LibraryItem.total_items and self.title?

LibraryItem.total_items it is an class attribute which can be accessed by all objects of parent and child classes and self.title is a instance attribute only for specific object and each object can have different title



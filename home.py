class Home:
    def __init__(self,user,menu):
        self.current_user = user
        self.menu = menu

    def index(self):
        print("Welcome back to Home Page".center(50,"-"))
        while True:
            print("Explore the Page:\n1.User Profile\n2.My Orders Page\n3.Menu Items\n4.My Cart\n5.Contact Us\n6.About Us\n7.Exit")
            choice = int(input("Choose one:"))
            if choice==1:
                self.user_profile()
            elif choice ==2:
                self.user_orders()
            elif choice==3:
                self.get_menu()
            elif choice ==4:
                self.user_cart()
            elif choice==5:
                self.contact_us()
            elif choice==6:
                self.about_us()
            elif choice==7:
                exit()
            else:
                print("choose Correct Option..!")

    def user_profile(self):
        self.user.user_details()

    def user_orders(self,user):
        self.user.my_orders()

    def get_menu(self,menu):
        self.menu.show_menu()
    
    def user_cart(self):
        self.user.my_cart()
    
    def contact_us(self):
        print("Contact Us".center(50,"-"))
        print("Mobile number: 90301xxxxx")
        print("Email: rcfservices@gmail.com")
        print('''Office Visit:
                flat no :101,
                Madhapur, Hyderbad , 5000581,
                Telangana, India''')
        
    def about_us(self):
        print("About Us".center(100,"-"))
        print('''Hey Welcome  you All to Our RCF Food Services , We are offer wide range of variety foods with good taste and healty.We Trust customer is the god to our businees so your satisfaction is very important to us .Thankyou for Choosing us.! We have started in 2001 , with these 24 yeas of successful experince in this fied help us to provide the quality over the quantity.
        Details:
                Comapny Name : RCF Food Services PVT Ltd
                Owner:  Ramesh Seela
                Employees Count = 500
                Services :
                            1. Food Service
                            2. Catering Serivices 
                            3. Event Management
                            
        For More Details Visit our Contact Detials Section.
                ''')

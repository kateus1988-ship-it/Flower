import psycopg2


class DBFacade:
    def __init__(self):
        self.DB_CONNECTION = psycopg2.connect(dbname='flowers_shop',
                                              host='localhost',
                                              user='postgres',
                                              password='1234',
                                              port=5432)
        self.DB_CURSOR = self.DB_CONNECTION.cursor()
        self.__create_table()

    def __create_table(self):
        add_user_guery = """

                        CREATE TABLE IF NOT EXISTS shop_order
                        (id SERIAL PRIMARY KEY, 
                        order_data DATE,
                        id_customer INT REFERENCES customers (id)
                        );

                        CREATE TABLE IF NOT EXISTS flowers 
                        (id SERIAL PRIMARY KEY, 
                        name VARCHAR(50), 
                        price NUMERIC(10,2), 
                        color VARCHAR(10)
                        );

                        CREATE TABLE IF NOT EXISTS flowers_in_order 
                        (id SERIAL PRIMARY KEY, 
                        quantity INTEGER, 
                        id_flower INT REFERENCES flowers (id), 
                        id_order INT REFERENCES shop_order (id) 
                        );

                        CREATE TABLE IF NOT EXISTS customers 
                        (id SERIAL PRIMARY KEY, 
                        name VARCHAR(50)
                        );
                        """
        self.DB_CURSOR.execute(add_user_guery)
        self.DB_CONNECTION.commit()

    def add_customers(self):
        customer_name = input('Inter your name: ')
        add_customers_query = """INSERT INTO customers(name) VALUES(%s);"""
        self.DB_CURSOR.execute(add_customers_query, (customer_name,))
        self.DB_CONNECTION.commit()

    def add_shop_order(self):
        order_data = input('Inter date: ')
        id_customer = input('Inter your id_customer: ')

        add_shop_order_query = """INSERT INTO shop_order(order_data, id_customer) VALUES(%s, %s);"""
        self.DB_CURSOR.execute(add_shop_order_query, (order_data, id_customer))
        self.DB_CONNECTION.commit()

    def add_flowers(self):
        flower_name = input('Enter flower name: ')
        flower_price = input('Enter flower price: ')
        flower_color = input('Enter flower color: ')
        add_flowers_query = """INSERT INTO flowers(name, price, color) VALUES(%s, %s, %s);"""
        self.DB_CURSOR.execute(add_flowers_query, (flower_name, flower_price, flower_color))
        self.DB_CONNECTION.commit()

    def add_flowers_in_order(self):
        quantity_flowers = input('Enter flower quantity: ')
        id_flower = input('Enter flower id: ')
        add_flowers_in_order_query = """INSERT INTO flowers_in_order(quantity) VALUES(%s);"""
        self.DB_CURSOR.execute(add_flowers_in_order_query, (quantity_flowers,))
        self.DB_CONNECTION.commit()

    def __del__(self):
        self.DB_CONNECTION.close()

    def show_all_flowers(self):
        flowers_query = """SELECT id, name, price, color FROM flowers;"""
        self.DB_CURSOR.execute(flowers_query)
        result = self.DB_CURSOR.fetchall()
        print(f"{result=}, {type(result)}")

        for cat in result:
            print(f"FLOWERS ---- id: {cat[0]}, name: {cat[1]}, price: {cat[2]}, color: {cat[3]}")

    def get_flowers_by_id(self):
        flowers_id = input('Enter flowers id: ')
        flowers_query = """SELECT  name FROM flowers WHERE id = %s;"""
        self.DB_CURSOR.execute(flowers_query, (flowers_id,))
        result = self.DB_CURSOR.fetchall()
        print(f"CATEGORY ---- name: {result[0]}")

    def show_all_order(self):
        order_query = """SELECT id, order_data, id_customer FROM shop_order;"""
        self.DB_CURSOR.execute(order_query)
        result = self.DB_CURSOR.fetchall()
        print(f"{result=}, {type(result)}")

        for cat in result:
            print(f"ORDER ---- id: {cat[0]}, order_data: {cat[1]}, id_customer: {cat[2]}")

    def get_order_by_id(self):
        order_id = input('Enter order id: ')
        order_query = """SELECT  order_data, id_customer FROM shop_order WHERE id = %s;"""
        self.DB_CURSOR.execute(order_query, (order_id,))
        result = self.DB_CURSOR.fetchall()
        print(f"ORDER ---- name: {result[0]}, price: {result[1]}")


db_facade = DBFacade()

while True:
    user_choice = input(
        'Enter an action (1 - add order, 2 - exit, 3 - add customer, 4 - add flowers, 5 - add flowers in order, 6 - show flowers, 7 - get flowers, 8 - show orders, 9 - get order): ')
    if user_choice == '2':
        break

    elif user_choice == '1':
        db_facade.add_shop_order()
    elif user_choice == '3':
        db_facade.add_customers()
    elif user_choice == '4':
        db_facade.add_flowers()
    elif user_choice == '5':
        db_facade.add_flowers_in_order()
    elif user_choice == '6':
        db_facade.show_all_flowers()
    elif user_choice == '7':
        db_facade.get_flowers_by_id()
    elif user_choice == '8':
        db_facade.show_all_order()
    elif user_choice == '9':
        db_facade.get_order_by_id()



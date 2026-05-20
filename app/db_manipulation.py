import mysql.connector

my_host = 'localhost',
my_user = 'your_username', #example
my_password = 'your_password', #example
my_port = '3306',
database = 'Client_cards'


class MySQL:
    def __init__(self, host, user, password, port, db_name):
        self.connection = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            port=port,
            database=db_name,
        )

    def write_all_data_bd(self):
        with self.connection.cursor() as cursor:
            cursor.execute("SHOW TABLES;")
            tables = [row[0] for row in cursor]
            for table_name in tables:
                cursor.execute("SELECT * FROM " + table_name + ";")
                with open(table_name + '.txt', 'w') as f:
                    for row in cursor:
                        f.write(str(row) + '\n')

    def add_patients(self, name, phone):
        insert_query = f"INSERT INTO `patients` (name, phone) VALUES (%s, %s)"
        with self.connection.cursor() as cursor:
            cursor.execute(insert_query, (name, phone))
            self.connection.commit()

    def del_patients(self, id):
        delete_query = f"DELETE FROM `patients` WHERE id = %s"
        with self.connection.cursor() as cursor:
            cursor.execute(delete_query, (id,))
            self.connection.commit()

    def update_patients_by_id(self, new_name, new_phone, id):
        update_query = f"UPDATE `patients` SET name = %s, phone = %s WHERE id = %s"
        with self.connection.cursor() as cursor:
            cursor.execute(update_query, (new_name, new_phone, id))
            self.connection.commit()

    def select_all_data_patients(self):
        select_all_rows = f"SELECT * FROM `patients`"
        with self.connection.cursor() as cursor:
            cursor.execute(select_all_rows)
            rows = cursor.fetchall()
            return rows

    def select_data_patients_by_name(self, name):
        select_all_rows = f"SELECT * FROM `patients` WHERE name LIKE %s"
        with self.connection.cursor() as cursor:
            name_with_wildcard = "%" + name + "%"
            cursor.execute(select_all_rows, (name_with_wildcard,))
            rows = cursor.fetchall()
            return rows

    def select_data_patients_by_id(self, id):
        patient_row = f"SELECT * FROM `patients` WHERE id = %s"
        with self.connection.cursor() as cursor:
            cursor.execute(patient_row, (id,))
            rows = cursor.fetchall()
            return rows

    def select_data_doctor_by_id(self, id):
        doctor_row = f"SELECT * FROM `doctors` WHERE id = %s"
        with self.connection.cursor() as cursor:
            cursor.execute(doctor_row, (id,))
            rows = cursor.fetchall()
            return rows

    def select_data_appointments_by_id_patient(self, id):
        appointment_row = f"SELECT * FROM `appointments` WHERE patient_id = %s"
        with self.connection.cursor() as cursor:
            cursor.execute(appointment_row, (id,))
            rows = cursor.fetchall()
            return rows

    def add_appointments(self, patient_id, doctors_id, date):
        insert_query = f"INSERT INTO `appointments` (patient_id, doctors_id, date) VALUES (%s, %s, %s)"
        with self.connection.cursor() as cursor:
            cursor.execute(insert_query, (patient_id, doctors_id, date))
            self.connection.commit()

    def select_data_doctor_by_name(self, name):
        select_all_rows = f"SELECT * FROM `doctors` WHERE name = %s"
        with self.connection.cursor() as cursor:
            cursor.execute(select_all_rows, (name,))
            rows = cursor.fetchall()
            return rows

    def select_all_data_doctors(self):
        select_all_rows = f"SELECT * FROM `doctors`"
        with self.connection.cursor() as cursor:
            cursor.execute(select_all_rows)
            rows = cursor.fetchall()
            return rows

    def update_change_by_id(self, doctors_id, date, price, id):
        update_query = f"UPDATE `appointments` SET doctors_id = %s, date = %s, price = %s WHERE id = %s"
        with self.connection.cursor() as cursor:
            cursor.execute(update_query, (doctors_id, date, price, id))
            self.connection.commit()

    def del_appointment(self, id):
        delete_query = f"DELETE FROM `appointments` WHERE id = %s"
        with self.connection.cursor() as cursor:
            cursor.execute(delete_query, (id,))
            self.connection.commit()

    def add_service(self, name, price, time, guarantee=None):
        if guarantee is None:
            insert_query = f"INSERT INTO `services` (name, price, time) VALUES (%s, %s, %s)"
            data = (name, price, time)
        else:
            insert_query = f"INSERT INTO `services` (name, price, time, guarantee) VALUES (%s, %s, %s, %s)"
            data = (name, price, time, guarantee)

        with self.connection.cursor() as cursor:
            cursor.execute(insert_query, data)
            self.connection.commit()

    def select_all_data_services(self):
        select_all_rows = f"SELECT * FROM `services`"
        with self.connection.cursor() as cursor:
            cursor.execute(select_all_rows)
            rows = cursor.fetchall()
            return rows

    def select_data_services_by_name(self, name):
        select_all_rows = f"SELECT * FROM `services` WHERE name LIKE %s"
        with self.connection.cursor() as cursor:
            name_with_wildcard = "%" + name + "%"
            cursor.execute(select_all_rows, (name_with_wildcard,))
            rows = cursor.fetchall()
            return rows

    def select_data_services_by_name_strictly(self, name):
        select_all_rows = f"SELECT * FROM `services` WHERE name = %s"
        with self.connection.cursor() as cursor:
            cursor.execute(select_all_rows, (name,))
            rows = cursor.fetchall()
            return rows

    def select_data_services_by_id(self, id):
        select_all_rows = f"SELECT * FROM `services` WHERE id = %s"
        with self.connection.cursor() as cursor:
            cursor.execute(select_all_rows, (id,))
            rows = cursor.fetchall()
            return rows

    def update_services_by_id(self, name, price, time, guarantee, id):
        update_query = f"UPDATE `services` SET name = %s, price = %s, time = %s, guarantee = %s WHERE id = %s"
        data = (name, price, time, guarantee, id)
        with self.connection.cursor() as cursor:
            cursor.execute(update_query, data)
            self.connection.commit()

    def del_services(self, id):
        delete_query = f"DELETE FROM `services` WHERE id = %s"
        with self.connection.cursor() as cursor:
            cursor.execute(delete_query, (id,))
            self.connection.commit()

    def select_data_appointments_by_id(self, id):
        appointment_row = f"SELECT * FROM `appointments` WHERE id = %s"
        with self.connection.cursor() as cursor:
            cursor.execute(appointment_row, (id,))
            rows = cursor.fetchall()
            return rows

    def add_appointment_services(self, appointment_id, service_id, teeth_numbers, status=None, photo_tooth=None):
        if status is None and photo_tooth is None:
            insert_query = f"INSERT INTO `appointment_services` (appointment_id, service_id, teeth_numbers) VALUES (%s, %s, %s)"
            data = (appointment_id, service_id, teeth_numbers)
        elif status is None:
            insert_query = f"INSERT INTO `appointment_services` (appointment_id, service_id, teeth_numbers, photo_tooth) VALUES (%s, %s, %s, %s)"
            data = (appointment_id, service_id, teeth_numbers, photo_tooth)
        elif photo_tooth is None:
            insert_query = f"INSERT INTO `appointment_services` (appointment_id, service_id, teeth_numbers, status) VALUES (%s, %s, %s, %s)"
            data = (appointment_id, service_id, teeth_numbers, status)
        else:
            insert_query = f"INSERT INTO `appointment_services` (appointment_id, service_id, teeth_numbers, status, photo_tooth) VALUES (%s, %s, %s, %s, %s)"
            data = (appointment_id, service_id, teeth_numbers, status, photo_tooth)
        with self.connection.cursor() as cursor:
            cursor.execute(insert_query, data)
            self.connection.commit()

    def select_data_appointment_services_by_id_appointment(self, id):
        appointment_services_row = f"SELECT * FROM `appointment_services` WHERE appointment_id = %s"
        with self.connection.cursor() as cursor:
            cursor.execute(appointment_services_row, (id,))
            rows = cursor.fetchall()
            return rows

    def del_appointment_services(self, id):
        delete_query = f"DELETE FROM `appointment_services` WHERE id = %s"
        with self.connection.cursor() as cursor:
            cursor.execute(delete_query, (id,))
            self.connection.commit()

    def update_appointment_services_by_id(self, appointment_services_id, teeth_numbers, status=None):
        if status is not None:
            update_query = f"UPDATE `appointment_services` SET teeth_numbers = %s, status = %s WHERE id = %s"
            data = (teeth_numbers, status, appointment_services_id)
        else:
            update_query = f"UPDATE `appointment_services` SET teeth_numbers = %s WHERE id = %s"
            data = (teeth_numbers, appointment_services_id)
        with self.connection.cursor() as cursor:
            cursor.execute(update_query, data)
            self.connection.commit()

    def select_data_appointment_services_by_id(self, id):
        appointment_services_row = f"SELECT * FROM `appointment_services` WHERE id = %s"
        with self.connection.cursor() as cursor:
            cursor.execute(appointment_services_row, (id,))
            rows = cursor.fetchall()
            return rows

    def update_appointment_by_id(self, price, id):
        update_query = f"UPDATE `appointments` SET price = %s WHERE id = %s"
        data = (price, id)
        with self.connection.cursor() as cursor:
            cursor.execute(update_query, data)
            self.connection.commit()

    def add_planned(self, date_start, date_end, name, phone):
        insert_query = f"INSERT INTO `planned` (date_start, date_end, name, phone) VALUES (%s, %s, %s, %s)"
        with self.connection.cursor() as cursor:
            cursor.execute(insert_query, (date_start, date_end, name, phone))
            self.connection.commit()

    def get_new_planned(self):
        select_all_rows = f"SELECT * FROM `planned` ORDER BY id DESC LIMIT 1;"
        with self.connection.cursor() as cursor:
            cursor.execute(select_all_rows)
            rows = cursor.fetchall()
            return rows

    def select_all_data_planned(self):
        select_all_rows = f"SELECT * FROM `planned`"
        with self.connection.cursor() as cursor:
            cursor.execute(select_all_rows)
            rows = cursor.fetchall()
            return rows

    def select_all_data_planned_by_id(self, id):
        select_all_rows = f"SELECT * FROM `planned` WHERE id = %s"
        with self.connection.cursor() as cursor:
            cursor.execute(select_all_rows, (id,))
            rows = cursor.fetchall()
            return rows

    def select_all_data_planned_by_date(self, date):
        date_year, date_month, date_day = date.year(), date.month(), date.day()
        select_all_rows = f"SELECT * FROM `planned` WHERE YEAR(date_start) = %s AND MONTH(date_start) = %s AND DAY(date_start) = %s"
        with self.connection.cursor() as cursor:
            cursor.execute(select_all_rows, (date_year, date_month, date_day))
            rows = cursor.fetchall()
            return rows

    def update_planned_by_id(self, date_start, date_end, name, phone, id):
        update_query = f"UPDATE `planned` SET date_start = %s, date_end = %s, name = %s, phone = %s WHERE id = %s"
        data = (date_start, date_end, name, phone, id)
        with self.connection.cursor() as cursor:
            cursor.execute(update_query, data)
            self.connection.commit()

    def del_planned_by_id(self, id):
        delete_query = f"DELETE FROM `planned` WHERE id = %s"
        with self.connection.cursor() as cursor:
            cursor.execute(delete_query, (id,))
            self.connection.commit()

    def add_app_planned_services(self, id_planned, service_id, teeth_numbers):
        insert_query = f"INSERT INTO `appointment_planned` (planned_id, service_id, teeth_numbers) VALUES (%s, %s, %s)"
        data = (id_planned, service_id, teeth_numbers)
        with self.connection.cursor() as cursor:
            cursor.execute(insert_query, data)
            self.connection.commit()

    def select_all_data_app_planned_by_id_planned(self, id_planned):
        app_planned_row = f"SELECT * FROM `appointment_planned` WHERE planned_id = %s"
        with self.connection.cursor() as cursor:
            cursor.execute(app_planned_row, (id_planned,))
            rows = cursor.fetchall()
            return rows

    def del_app_planned_by_id(self, id):
        delete_query = f"DELETE FROM `appointment_planned` WHERE id = %s"
        with self.connection.cursor() as cursor:
            cursor.execute(delete_query, (id,))
            self.connection.commit()

    def select_occupied_time_by_date_start(self, select_date_start):
        app_planned_row = f"SELECT * FROM `planned` WHERE date_start + date_end > %s ORDER BY date_start ASC"
        with self.connection.cursor() as cursor:
            cursor.execute(app_planned_row, (select_date_start,))
            rows = cursor.fetchall()
            return rows

    def add_doctor(self, name, phone):
        insert_query = f"INSERT INTO `doctors` (name, phone) VALUES (%s, %s)"
        with self.connection.cursor() as cursor:
            cursor.execute(insert_query, (name, phone))
            self.connection.commit()

    def update_doctors_by_id(self, new_name, new_phone, id):
        update_query = f"UPDATE `doctors` SET name = %s, phone = %s WHERE id = %s"
        with self.connection.cursor() as cursor:
            cursor.execute(update_query, (new_name, new_phone, id))
            self.connection.commit()

    def select_all_data_appointment(self):
        appointments_row = f"SELECT * FROM `appointments`"
        with self.connection.cursor() as cursor:
            cursor.execute(appointments_row)
            rows = cursor.fetchall()
            return rows

    def __del__(self):
        self.connection.close()


mydb = MySQL(my_host[0], my_user[0], my_password[0], my_port[0], database)

import mysql.connector
import pandas as pd
import streamlit as st
from datetime import datetime

# Database connection with enhanced configuration
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="pes1ug20cs250",
    database="campus_residence_pro",
    autocommit=True,
    charset='utf8mb4',
    collation='utf8mb4_unicode_ci'
)
c = mydb.cursor()


def create_table():
    # Enhanced Residence Hall table
    c.execute('''
        CREATE TABLE IF NOT EXISTS `residence_hall` (
            `hall_id` int(10) NOT NULL AUTO_INCREMENT,
            `hall_name` varchar(255) NOT NULL,
            `address` text,
            `total_rooms` int DEFAULT 0,
            `occupied_rooms` int DEFAULT 0,
            `monthly_rate` decimal(10,2) DEFAULT 0.00,
            `amenities` text,
            `created_at` timestamp DEFAULT CURRENT_TIMESTAMP,
            `updated_at` timestamp DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
            PRIMARY KEY (`hall_id`)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
    ''')
    
    # Enhanced Student Resident table
    c.execute('''
        CREATE TABLE IF NOT EXISTS `student_resident` (
            `resident_id` varchar(255) NOT NULL,
            `first_name` varchar(255) NOT NULL,
            `last_name` varchar(255) NOT NULL,
            `email` varchar(255) UNIQUE,
            `phone_number` varchar(20) NOT NULL,
            `department` varchar(100) NOT NULL,
            `academic_year` varchar(20) NOT NULL,
            `enrollment_date` date,
            `hall_id` int(10) DEFAULT NULL,
            `room_id` int(10) DEFAULT NULL,
            `emergency_contact` varchar(20),
            `dietary_restrictions` text,
            `special_needs` text,
            `status` enum('active', 'inactive', 'suspended') DEFAULT 'active',
            `created_at` timestamp DEFAULT CURRENT_TIMESTAMP,
            `updated_at` timestamp DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
            PRIMARY KEY (`resident_id`),
            KEY `hall_id` (`hall_id`),
            KEY `room_id` (`room_id`),
            FOREIGN KEY (`hall_id`) REFERENCES `residence_hall` (`hall_id`) ON DELETE CASCADE ON UPDATE CASCADE
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
    ''')
    
    # Enhanced Residence Manager table
    c.execute('''
        CREATE TABLE IF NOT EXISTS `residence_manager` (
            `manager_id` int(10) NOT NULL AUTO_INCREMENT,
            `username` varchar(255) NOT NULL UNIQUE,
            `first_name` varchar(255) NOT NULL,
            `last_name` varchar(255) NOT NULL,
            `email` varchar(255) UNIQUE,
            `phone_number` varchar(20) NOT NULL,
            `hall_id` int(10) NOT NULL,
            `password_hash` LONGTEXT NOT NULL,
            `role` enum('manager', 'admin', 'supervisor') DEFAULT 'manager',
            `is_active` tinyint(1) DEFAULT 1,
            `last_login` timestamp NULL,
            `created_at` timestamp DEFAULT CURRENT_TIMESTAMP,
            PRIMARY KEY (`manager_id`),
            KEY `hall_id` (`hall_id`),
            FOREIGN KEY (`hall_id`) REFERENCES `residence_hall` (`hall_id`) ON DELETE CASCADE ON UPDATE CASCADE
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
    ''')
    
    # Enhanced Visitor Log table
    c.execute('''
        CREATE TABLE IF NOT EXISTS `visitor_log` (
            `visitor_id` int NOT NULL AUTO_INCREMENT,
            `visitor_name` varchar(100) NOT NULL,
            `visitor_phone` varchar(20),
            `visitor_email` varchar(255),
            `resident_id` varchar(255) NOT NULL,
            `check_in_time` datetime NOT NULL,
            `check_out_time` datetime NULL,
            `purpose` varchar(255),
            `vehicle_plate` varchar(20),
            `status` enum('checked_in', 'checked_out', 'expired') DEFAULT 'checked_in',
            `created_at` timestamp DEFAULT CURRENT_TIMESTAMP,
            PRIMARY KEY (`visitor_id`),
            KEY `resident_id` (`resident_id`),
            FOREIGN KEY (`resident_id`) REFERENCES `student_resident` (`resident_id`) ON DELETE CASCADE ON UPDATE CASCADE
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
    ''')
    
    # New Room Booking table
    c.execute('''
        CREATE TABLE IF NOT EXISTS `room_booking` (
            `booking_id` int NOT NULL AUTO_INCREMENT,
            `resident_id` varchar(255) NOT NULL,
            `room_id` int NOT NULL,
            `booking_type` enum('permanent', 'temporary', 'event') DEFAULT 'permanent',
            `start_date` date NOT NULL,
            `end_date` date,
            `booking_status` enum('pending', 'confirmed', 'cancelled', 'completed') DEFAULT 'pending',
            `special_requirements` text,
            `created_at` timestamp DEFAULT CURRENT_TIMESTAMP,
            `updated_at` timestamp DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
            PRIMARY KEY (`booking_id`),
            KEY `resident_id` (`resident_id`),
            KEY `room_id` (`room_id`),
            FOREIGN KEY (`resident_id`) REFERENCES `student_resident` (`resident_id`) ON DELETE CASCADE ON UPDATE CASCADE
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
    ''')
    
    # New Payment Record table
    c.execute('''
        CREATE TABLE IF NOT EXISTS `payment_record` (
            `payment_id` int NOT NULL AUTO_INCREMENT,
            `resident_id` varchar(255) NOT NULL,
            `amount` decimal(10,2) NOT NULL,
            `payment_type` enum('rent', 'deposit', 'fine', 'maintenance', 'other') NOT NULL,
            `payment_method` enum('cash', 'card', 'bank_transfer', 'online') NOT NULL,
            `payment_date` date NOT NULL,
            `due_date` date,
            `status` enum('pending', 'completed', 'failed', 'refunded') DEFAULT 'pending',
            `transaction_id` varchar(255),
            `notes` text,
            `created_at` timestamp DEFAULT CURRENT_TIMESTAMP,
            PRIMARY KEY (`payment_id`),
            KEY `resident_id` (`resident_id`),
            FOREIGN KEY (`resident_id`) REFERENCES `student_resident` (`resident_id`) ON DELETE CASCADE ON UPDATE CASCADE
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
    ''')
    
    # Room table (simplified for new structure)
    c.execute('''
        CREATE TABLE IF NOT EXISTS `room` (
            `room_id` int NOT NULL AUTO_INCREMENT,
            `hall_id` int NOT NULL,
            `room_number` varchar(20) NOT NULL,
            `floor_number` int,
            `room_type` enum('single', 'double', 'triple', 'quad', 'suite') DEFAULT 'single',
            `is_occupied` tinyint(1) DEFAULT 0,
            `monthly_rate` decimal(10,2),
            `amenities` text,
            `created_at` timestamp DEFAULT CURRENT_TIMESTAMP,
            PRIMARY KEY (`room_id`),
            KEY `hall_id` (`hall_id`),
            FOREIGN KEY (`hall_id`) REFERENCES `residence_hall` (`hall_id`) ON DELETE CASCADE ON UPDATE CASCADE
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
    ''')
    

# Enhanced CRUD functions for new table structure

def add_student_resident(resident_id, first_name, last_name, email, phone_number, department, academic_year, hall_id, room_id, emergency_contact=None, dietary_restrictions=None, special_needs=None):
    """Add a new student resident to the system"""
    c.execute('''
        INSERT INTO student_resident 
        (resident_id, first_name, last_name, email, phone_number, department, academic_year, 
         hall_id, room_id, emergency_contact, dietary_restrictions, special_needs, enrollment_date) 
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    ''', (resident_id, first_name, last_name, email, phone_number, department, academic_year, 
          hall_id, room_id, emergency_contact, dietary_restrictions, special_needs, datetime.now().date()))
    mydb.commit()

def add_residence_manager(username, first_name, last_name, email, phone_number, hall_id, password_hash, role='manager'):
    """Add a new residence manager"""
    c.execute('''
        INSERT INTO residence_manager 
        (username, first_name, last_name, email, phone_number, hall_id, password_hash, role) 
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    ''', (username, first_name, last_name, email, phone_number, hall_id, password_hash, role))
    mydb.commit()

def add_visitor_log(visitor_name, visitor_phone, visitor_email, resident_id, check_in_time, purpose=None, vehicle_plate=None):
    """Add a new visitor log entry"""
    c.execute('''
        INSERT INTO visitor_log 
        (visitor_name, visitor_phone, visitor_email, resident_id, check_in_time, purpose, vehicle_plate) 
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    ''', (visitor_name, visitor_phone, visitor_email, resident_id, check_in_time, purpose, vehicle_plate))
    mydb.commit()

def add_room_booking(resident_id, room_id, booking_type, start_date, end_date=None, special_requirements=None):
    """Add a new room booking"""
    c.execute('''
        INSERT INTO room_booking 
        (resident_id, room_id, booking_type, start_date, end_date, special_requirements) 
        VALUES (%s, %s, %s, %s, %s, %s)
    ''', (resident_id, room_id, booking_type, start_date, end_date, special_requirements))
    mydb.commit()

def add_payment_record(resident_id, amount, payment_type, payment_method, payment_date, due_date=None, transaction_id=None, notes=None):
    """Add a new payment record"""
    c.execute('''
        INSERT INTO payment_record 
        (resident_id, amount, payment_type, payment_method, payment_date, due_date, transaction_id, notes) 
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    ''', (resident_id, amount, payment_type, payment_method, payment_date, due_date, transaction_id, notes))
    mydb.commit()

# Legacy functions for backward compatibility (updated to work with new tables)
def add_data(resident_id, first_name, last_name, phone_number, department, academic_year, hall_id, room_id):
    """Legacy function - maps to new student_resident table"""
    add_student_resident(resident_id, first_name, last_name, None, phone_number, department, academic_year, hall_id, room_id)

def add_data_VISITOR(visitor_id, check_in_time, check_out_time, visitor_name, resident_id):
    """Legacy function - maps to new visitor_log table"""
    add_visitor_log(visitor_name, None, None, resident_id, check_in_time)

def add_data_HOSTELMANAGER(manager_id, username, first_name, last_name, phone_number, hall_id, password_hash, is_admin):
    """Legacy function - maps to new residence_manager table"""
    role = 'admin' if is_admin == '1' else 'manager'
    add_residence_manager(username, first_name, last_name, None, phone_number, hall_id, password_hash, role)

# Enhanced view functions for new table structure

def view_all_student_residents():
    """Get all student residents with enhanced information"""
    c.execute('''
        SELECT sr.*, rh.hall_name, r.room_number, r.room_type 
        FROM student_resident sr 
        LEFT JOIN residence_hall rh ON sr.hall_id = rh.hall_id 
        LEFT JOIN room r ON sr.room_id = r.room_id 
        ORDER BY sr.created_at DESC
    ''')
    data = c.fetchall()
    return data

def view_all_residence_managers():
    """Get all residence managers with hall information"""
    c.execute('''
        SELECT rm.*, rh.hall_name 
        FROM residence_manager rm 
        LEFT JOIN residence_hall rh ON rm.hall_id = rh.hall_id 
        ORDER BY rm.created_at DESC
    ''')
    data = c.fetchall()
    return data

def view_all_visitor_logs():
    """Get all visitor logs with resident information"""
    c.execute('''
        SELECT vl.*, sr.first_name, sr.last_name, sr.room_id 
        FROM visitor_log vl 
        LEFT JOIN student_resident sr ON vl.resident_id = sr.resident_id 
        ORDER BY vl.created_at DESC
    ''')
    data = c.fetchall()
    return data

def view_all_room_bookings():
    """Get all room bookings with resident and room information"""
    c.execute('''
        SELECT rb.*, sr.first_name, sr.last_name, r.room_number, rh.hall_name 
        FROM room_booking rb 
        LEFT JOIN student_resident sr ON rb.resident_id = sr.resident_id 
        LEFT JOIN room r ON rb.room_id = r.room_id 
        LEFT JOIN residence_hall rh ON r.hall_id = rh.hall_id 
        ORDER BY rb.created_at DESC
    ''')
    data = c.fetchall()
    return data

def view_all_payment_records():
    """Get all payment records with resident information"""
    c.execute('''
        SELECT pr.*, sr.first_name, sr.last_name, sr.room_id 
        FROM payment_record pr 
        LEFT JOIN student_resident sr ON pr.resident_id = sr.resident_id 
        ORDER BY pr.created_at DESC
    ''')
    data = c.fetchall()
    return data

# Legacy functions for backward compatibility
def view_all_data():
    """Legacy function - maps to new student_resident table"""
    return view_all_student_residents()

def view_all_manager():
    """Legacy function - maps to new residence_manager table"""
    return view_all_residence_managers()

def view_all_visitor():
    """Legacy function - maps to new visitor_log table"""
    return view_all_visitor_logs()

def view_only_student_names():
    """Legacy function - get student names for selection"""
    c.execute('SELECT first_name FROM student_resident ORDER BY first_name')
    data = c.fetchall()
    return data

def view_only_manager():
    """Legacy function - get manager IDs for selection"""
    c.execute('SELECT manager_id FROM residence_manager ORDER BY manager_id')
    data = c.fetchall()
    return data

def view_only_visitor():
    """Legacy function - get visitor IDs for selection"""
    c.execute('SELECT visitor_id FROM visitor_log ORDER BY visitor_id')
    data = c.fetchall()
    return data

def get_details(STUD_ID):
    c.execute('SELECT * FROM STUDENT WHERE FName="{}"'.format(STUD_ID))
    data = c.fetchall()
    return data



def edit_details(new_STUD_ID,new_NAME1,new_NAME2,new_PH_NO,new_DEPARTMENT,new_YEAR , new_H_ID,  new_R_ID,STUD_ID,NAME1,NAME2,PH_NO,DEPARTMENT,YEAR,H_ID,R_ID):
    c.execute("UPDATE student SET Student_id=%s, Fname=%s, Lname=%s, Mob_no=%s, Dept=%s, Year_of_study=%s,Hostel_id=%s,Room_id=%s WHERE "
              "Student_id=%s and Fname=%s and Lname=%s and Mob_no=%s and Dept=%s and Year_of_study=%s and Hostel_id=%s and Room_id=%s" , (new_STUD_ID,new_NAME1,new_NAME2,new_PH_NO,new_DEPARTMENT,new_YEAR , new_H_ID,  new_R_ID,STUD_ID,NAME1,NAME2,PH_NO,DEPARTMENT,YEAR,H_ID,R_ID))
    mydb.commit()
    data = c.fetchall()
    return data


def delete_data(STUD_ID):
    c.execute('DELETE FROM student WHERE FName="{}"'.format(STUD_ID))
    mydb.commit()
def delete_data_hostel_manager(Hostel_man_id):
    c.execute('DELETE FROM customer_details WHERE hostel_man_id="{}"'.format(Hostel_man_id))
    mydb.commit()

def delete_visitor(VISITOR_ID):
    c.execute('DELETE FROM car_category WHERE VISITOR_ID="{}"'.format(VISITOR_ID))
    mydb.commit()
    
def quer():  
    with st.form(key="form1"):
        str1=st.text_area("Enter the query here:")
        submit=st.form_submit_button("Submit")
        if(submit):
            try:
                c.execute(str1)
                df=pd.DataFrame(c.fetchall())
                st.table(df)
            except mysql.connector.Error as e:
                st.warning(e)
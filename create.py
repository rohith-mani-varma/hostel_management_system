import streamlit as st
from database import add_data, add_data_VISITOR, add_data_HOSTELMANAGER, add_student_resident, add_residence_manager, add_visitor_log, add_room_booking, add_payment_record
from datetime import datetime, date

def create(table):
    if table == 'student_resident':
        st.markdown("### 👨‍🎓 Add New Student Resident")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            resident_id = st.text_input("Resident ID:", placeholder="e.g., RES001")
            first_name = st.text_input("First Name:", placeholder="John")
            last_name = st.text_input("Last Name:", placeholder="Doe")
            email = st.text_input("Email:", placeholder="john.doe@university.edu")
        
        with col2:
            phone_number = st.text_input("Phone Number:", placeholder="+1-234-567-8900")
            department = st.selectbox("Department:", ["Computer Science", "Engineering", "Business", "Medicine", "Arts", "Science"])
            academic_year = st.selectbox("Academic Year:", ["2024", "2023", "2022", "2021"])
            hall_id = st.number_input("Hall ID:", min_value=1, value=1)
        
        with col3:
            room_id = st.number_input("Room ID:", min_value=1, value=1)
            emergency_contact = st.text_input("Emergency Contact:", placeholder="+1-234-567-8901")
            dietary_restrictions = st.text_area("Dietary Restrictions:", placeholder="Vegetarian, Allergies, etc.")
            special_needs = st.text_area("Special Needs:", placeholder="Wheelchair access, etc.")
        
        if st.button("Add Resident", type="primary"):
            if resident_id and first_name and last_name and phone_number and department and academic_year:
                add_student_resident(resident_id, first_name, last_name, email, phone_number, department, academic_year, hall_id, room_id, emergency_contact, dietary_restrictions, special_needs)
                st.success(f"✅ Successfully added resident: {first_name} {last_name} (ID: {resident_id})")
            else:
                st.error("❌ Please fill in all required fields (marked with *)")
    
    elif table == 'residence_manager':
        st.markdown("### 🏢 Add New Residence Manager")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            username = st.text_input("Username:", placeholder="manager_username")
            first_name = st.text_input("First Name:", placeholder="Jane")
            last_name = st.text_input("Last Name:", placeholder="Smith")
            email = st.text_input("Email:", placeholder="jane.smith@university.edu")
        
        with col2:
            phone_number = st.text_input("Phone Number:", placeholder="+1-234-567-8900")
            hall_id = st.number_input("Hall ID:", min_value=1, value=1)
            password_hash = st.text_input("Password Hash:", placeholder="hashed_password")
            role = st.selectbox("Role:", ["manager", "admin", "supervisor"])
        
        if st.button("Add Manager", type="primary"):
            if username and first_name and last_name and phone_number and hall_id and password_hash:
                add_residence_manager(username, first_name, last_name, email, phone_number, hall_id, password_hash, role)
                st.success(f"✅ Successfully added manager: {first_name} {last_name} (Username: {username})")
            else:
                st.error("❌ Please fill in all required fields")
    
    elif table == 'visitor_log':
        st.markdown("### 👥 Add Visitor Entry")
        
        col1, col2 = st.columns(2)
        with col1:
            visitor_name = st.text_input("Visitor Name:", placeholder="John Smith")
            visitor_phone = st.text_input("Visitor Phone:", placeholder="+1-234-567-8900")
            visitor_email = st.text_input("Visitor Email:", placeholder="john@email.com")
            resident_id = st.text_input("Resident ID:", placeholder="RES001")
        
        with col2:
            check_in_time = st.datetime_input("Check-in Time:", value=datetime.now())
            purpose = st.text_input("Purpose of Visit:", placeholder="Family visit, Meeting, etc.")
            vehicle_plate = st.text_input("Vehicle Plate (if applicable):", placeholder="ABC-123")
        
        if st.button("Add Visitor Entry", type="primary"):
            if visitor_name and resident_id and check_in_time:
                add_visitor_log(visitor_name, visitor_phone, visitor_email, resident_id, check_in_time, purpose, vehicle_plate)
                st.success(f"✅ Successfully added visitor: {visitor_name}")
            else:
                st.error("❌ Please fill in all required fields")
    
    elif table == 'room_booking':
        st.markdown("### 🏠 Create Room Booking")
        
        col1, col2 = st.columns(2)
        with col1:
            resident_id = st.text_input("Resident ID:", placeholder="RES001")
            room_id = st.number_input("Room ID:", min_value=1, value=1)
            booking_type = st.selectbox("Booking Type:", ["permanent", "temporary", "event"])
            start_date = st.date_input("Start Date:", value=date.today())
        
        with col2:
            end_date = st.date_input("End Date (optional):", value=None)
            special_requirements = st.text_area("Special Requirements:", placeholder="Accessibility needs, etc.")
        
        if st.button("Create Booking", type="primary"):
            if resident_id and room_id and start_date:
                add_room_booking(resident_id, room_id, booking_type, start_date, end_date, special_requirements)
                st.success(f"✅ Successfully created booking for resident {resident_id}")
            else:
                st.error("❌ Please fill in all required fields")
    
    elif table == 'payment_record':
        st.markdown("### 💳 Record Payment")
        
        col1, col2 = st.columns(2)
        with col1:
            resident_id = st.text_input("Resident ID:", placeholder="RES001")
            amount = st.number_input("Amount ($):", min_value=0.01, value=500.00, step=0.01)
            payment_type = st.selectbox("Payment Type:", ["rent", "deposit", "fine", "maintenance", "other"])
            payment_method = st.selectbox("Payment Method:", ["cash", "card", "bank_transfer", "online"])
        
        with col2:
            payment_date = st.date_input("Payment Date:", value=date.today())
            due_date = st.date_input("Due Date (optional):", value=None)
            transaction_id = st.text_input("Transaction ID (optional):", placeholder="TXN123456")
            notes = st.text_area("Notes:", placeholder="Payment notes...")
        
        if st.button("Record Payment", type="primary"):
            if resident_id and amount and payment_type and payment_method and payment_date:
                add_payment_record(resident_id, amount, payment_type, payment_method, payment_date, due_date, transaction_id, notes)
                st.success(f"✅ Successfully recorded payment of ${amount} for resident {resident_id}")
            else:
                st.error("❌ Please fill in all required fields")

    # Legacy support for old table names
    elif table == 'student':
        st.markdown("### 👨‍🎓 Add New Student (Legacy)")
        col1, col2, col3 = st.columns(3)
        with col1:
            STUD_ID = st.text_input("Student ID:")
            NAME1 = st.text_input("First Name:")
            NAME2 = st.text_input("Last Name:")
        with col2:
            PH_NO = st.text_input("Phone Number:")
            DEPARTMENT = st.text_input("Department:")
            YEAR = st.text_input("Academic Year:")
        with col3:
            H_ID = st.text_input("Hall ID:")
            R_ID = st.text_input("Room ID:")
        
        if st.button("Add Student"):
            add_data(STUD_ID, NAME1, NAME2, PH_NO, DEPARTMENT, YEAR, H_ID, R_ID)
            st.success("Successfully added student: {}".format(STUD_ID))


    # Legacy support for old table names
    elif table == 'visitor':
        st.markdown("### 👥 Add Visitor (Legacy)")
        col1, col2 = st.columns(2)
        with col1:
            VISITOR_ID = st.text_input("Visitor ID:")
            IN_TIME = st.text_input("Check-in Time:")
            OUT_TIME = st.text_input("Check-out Time:")
        with col2:
            NAME = st.text_input("Visitor Name:")
            STUDENT_ID = st.text_input("Student ID:")
        
        if st.button("Add Visitor"):
            add_data_VISITOR(VISITOR_ID, IN_TIME, OUT_TIME, NAME, STUDENT_ID)
            st.success("Successfully added visitor: {}".format(VISITOR_ID))

    elif table == 'hostel_manager':
        st.markdown("### 🏢 Add Manager (Legacy)")
        col1, col2, col3 = st.columns(3)
        with col1:
            HOSTEL_MAN_ID = st.text_input("Manager ID:")
            USERNAME = st.text_input("Username:")
            FNAME = st.text_input("First Name:")
        with col2:
            LNAME = st.text_input("Last Name:")
            MOB_NO = st.text_input("Mobile Number:")
            HOSTEL_ID = st.text_input("Hostel ID:")
        with col3:
            PWD = st.text_input("Password:")
            ISADMIN = st.selectbox("Is Admin (1/0):", ["1", "0"])
        
        if st.button("Add Manager"):
            add_data_HOSTELMANAGER(HOSTEL_MAN_ID, USERNAME, FNAME, LNAME, MOB_NO, HOSTEL_ID, PWD, ISADMIN)
            st.success("Successfully added manager: {}".format(HOSTEL_MAN_ID))
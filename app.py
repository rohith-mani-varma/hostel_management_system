import streamlit as st
import mysql.connector
from datetime import datetime

from create import create
from database import create_table,quer
from delete import delete
from read import read
from update import update

# Configure page
st.set_page_config(
    page_title="CampusResidence Pro",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded"
)

def main():
    # Custom CSS for better styling
    st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    .sidebar .sidebar-content {
        background-color: #f0f2f6;
    }
    .metric-card {
        background-color: #ffffff;
        padding: 1rem;
        border-radius: 0.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin: 0.5rem 0;
    }
    </style>
    """, unsafe_allow_html=True)
    
    st.markdown('<h1 class="main-header">🏢 CampusResidence Pro</h1>', unsafe_allow_html=True)
    st.markdown("### Advanced Student Accommodation Management Platform")
    
    # Sidebar with enhanced menu
    with st.sidebar:
        st.image("https://via.placeholder.com/200x100/1f77b4/ffffff?text=CampusResidence", width=200)
        st.markdown("---")
        
        menu = ["📊 Dashboard", "👥 Add Resident", "📋 View Records", "✏️ Edit Records", "🗑️ Remove Records", "🔍 Advanced Query", "💰 Payment Center", "🔧 Maintenance"]
        choice = st.selectbox("Navigation Menu", menu)
        
        st.markdown("---")
        table_names = ["residence_manager", "visitor_log", "student_resident", "room_booking", "payment_record"]
        table = st.selectbox("Select Data Table", table_names)
        
        # Quick stats
        st.markdown("### 📈 Quick Stats")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Total Residents", "156", "↑ 12")
        with col2:
            st.metric("Occupancy Rate", "87%", "↑ 3%")

    create_table()
    
    # Dashboard view
    if choice == "📊 Dashboard":
        st.markdown("## 🏠 Residence Overview")
        
        # Key metrics
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Residents", "156", "↑ 12")
        with col2:
            st.metric("Available Rooms", "23", "↓ 5")
        with col3:
            st.metric("Monthly Revenue", "$45,230", "↑ 8%")
        with col4:
            st.metric("Maintenance Tickets", "7", "↓ 3")
        
        # Recent activity
        st.markdown("### 📈 Recent Activity")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**Recent Check-ins**")
            st.write("• John Smith - Room 205A")
            st.write("• Sarah Johnson - Room 312B")
            st.write("• Mike Chen - Room 108C")
        
        with col2:
            st.markdown("**Pending Requests**")
            st.write("• Room transfer - Alex Brown")
            st.write("• Maintenance - Room 205A")
            st.write("• Visitor approval - Maria Garcia")
    
    elif choice == "👥 Add Resident":
        if table == 'residence_manager':
            st.subheader("🏢 Add New Residence Manager")
            create(table)
        elif table == 'student_resident':
            st.subheader("👨‍🎓 Add New Student Resident")
            create(table)
        elif table == 'visitor_log':
            st.subheader("👥 Add Visitor Entry")
            create(table)
        elif table == 'room_booking':
            st.subheader("🏠 Create Room Booking")
            create(table)
        elif table == 'payment_record':
            st.subheader("💳 Record Payment")
            create(table)
    
    elif choice == "📋 View Records":
        if table == 'residence_manager':
            st.subheader("🏢 Residence Managers")
            read(table)
        elif table == 'student_resident':
            st.subheader("👨‍🎓 Student Residents")
            read(table)
        elif table == 'visitor_log':
            st.subheader("👥 Visitor Log")
            read(table)
        elif table == 'room_booking':
            st.subheader("🏠 Room Bookings")
            read(table)
        elif table == 'payment_record':
            st.subheader("💳 Payment Records")
            read(table)

    elif choice == "✏️ Edit Records":
        if table == 'student_resident':
            st.subheader("✏️ Edit Student Resident Details")
            update(table)
        else:
            st.warning("⚠️ Editing is currently only available for Student Residents")

    elif choice == "🗑️ Remove Records":
        if table == 'residence_manager':
            st.subheader("🗑️ Remove Residence Manager")
            delete(table)
        elif table == 'student_resident':
            st.subheader("🗑️ Remove Student Resident")
            delete(table)
        elif table == 'visitor_log':
            st.subheader("🗑️ Remove Visitor Entry")
            delete(table)
        elif table == 'room_booking':
            st.subheader("🗑️ Cancel Room Booking")
            delete(table)
        elif table == 'payment_record':
            st.subheader("🗑️ Remove Payment Record")
            delete(table)

    elif choice == "🔍 Advanced Query":
        st.subheader("🔍 Database Query Interface")
        st.info("💡 Use this tool to run custom SQL queries on the database")
        quer()
    
    elif choice == "💰 Payment Center":
        st.subheader("💰 Payment Management Center")
        st.info("🚧 Payment center features coming soon! This will include billing, payment tracking, and financial reports.")
        
        # Placeholder for payment features
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Outstanding Payments", "$12,450", "↓ $2,100")
        with col2:
            st.metric("This Month's Revenue", "$45,230", "↑ 8%")
    
    elif choice == "🔧 Maintenance":
        st.subheader("🔧 Maintenance Management")
        st.info("🚧 Maintenance system coming soon! This will include work order tracking, maintenance scheduling, and asset management.")
        
        # Placeholder for maintenance features
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Open Tickets", "7", "↓ 3")
        with col2:
            st.metric("Completed Today", "12", "↑ 4")
        with col3:
            st.metric("Avg. Response Time", "2.3 hrs", "↓ 0.5 hrs")

if __name__ == '__main__':
    main()
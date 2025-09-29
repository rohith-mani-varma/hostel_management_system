# CampusResidence Pro - Setup Guide

## Quick Start

### Prerequisites
- Python 3.8 or higher
- MySQL 8.0 or higher

### Installation Steps

1. **Download the Project**
   - Extract the project files to your desired location

2. **Install Python Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set Up MySQL Database**
   ```bash
   # Start MySQL service
   sudo service mysql start  # Linux/Mac
   # or
   net start mysql  # Windows
   
   # Create database and import schema
   mysql -u root -p < database_schema.sql
   ```

4. **Configure Database Connection**
   Edit `residence_database.py` and update the connection parameters:
   ```python
   mydb = mysql.connector.connect(
       host="localhost",
       user="your_username",
       password="your_password",
       database="campus_residence_pro"
   )
   ```

5. **Run the Application**
   ```bash
   python run_campus_residence.py
   ```

6. **Access the Application**
   Open your browser and go to: `http://localhost:8501`

## 🚀 Features Overview

### Core Features
- **Student Resident Management**: Add, view, edit, and remove student residents
- **Room Management**: Track room assignments and availability
- **Visitor Management**: Log and track visitor entries
- **Payment Tracking**: Record and monitor payment transactions
- **Maintenance Requests**: Submit and track maintenance issues
- **Announcements**: Create and manage announcements

### Advanced Features
- **Dashboard Analytics**: Real-time metrics and statistics
- **Room Booking System**: Temporary and permanent room bookings
- **Multi-hall Support**: Manage multiple residence halls
- **Role-based Access**: Different permission levels for managers
- **Data Export**: Export data to Excel/CSV formats
- **Advanced Queries**: Custom SQL query interface

## 📊 Database Schema

The system uses a comprehensive MySQL database with the following main tables:

- `residence_hall` - Hall information and capacity
- `room` - Room details and availability
- `student_resident` - Student resident information
- `residence_manager` - Manager accounts and permissions
- `visitor_log` - Visitor tracking and check-in/out
- `room_booking` - Room booking and reservations
- `payment_record` - Payment transactions and history
- `maintenance_request` - Maintenance tickets and tracking
- `announcement` - System announcements and notices

## 🔧 Configuration

### Environment Variables (Optional)
Create a `.env` file for sensitive configuration:
```
DB_HOST=localhost
DB_USER=your_username
DB_PASSWORD=your_password
DB_NAME=campus_residence_pro
```

### Customization
- **Themes**: Modify CSS in `campus_residence_app.py`
- **Database**: Update schema in `campus_residence_schema.sql`
- **Features**: Add new functionality in respective modules

## 🐛 Troubleshooting

### Common Issues

1. **Database Connection Failed**
   - Ensure MySQL is running
   - Check username/password
   - Verify database exists

2. **Module Import Errors**
   - Run `pip install -r requirements.txt`
   - Check Python version (3.8+)

3. **Port Already in Use**
   - Change port in `run_campus_residence.py`
   - Kill existing Streamlit processes

4. **Permission Errors**
   - Check file permissions
   - Run with appropriate user privileges

### Getting Help
- Check the logs in the terminal
- Review error messages carefully
- Ensure all dependencies are installed

## 📈 Performance Optimization

### Database Optimization
- Create indexes on frequently queried columns
- Regular database maintenance
- Monitor query performance

### Application Optimization
- Use connection pooling for high traffic
- Implement caching for frequently accessed data
- Regular code optimization

## 🔒 Security Considerations

### Database Security
- Use strong passwords
- Limit database user permissions
- Enable SSL connections in production

### Application Security
- Implement proper authentication
- Validate all user inputs
- Use HTTPS in production
- Regular security updates

## 🚀 Deployment

### Local Development
- Use the provided setup instructions
- Enable debug mode for development

### Production Deployment
- Use a production WSGI server
- Set up proper database backups
- Configure reverse proxy (nginx)
- Enable SSL certificates
- Set up monitoring and logging

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📞 Support

For support and questions:
- Create an issue in the repository
- Check the documentation
- Review the troubleshooting guide

---

**CampusResidence Pro** - Revolutionizing student accommodation management! 🏢✨

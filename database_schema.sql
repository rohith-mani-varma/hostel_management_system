-- CampusResidence Pro Database Schema
-- Advanced Student Accommodation Management System
-- Version: 2.0
-- Created: 2024

-- Drop existing database and create new one
DROP DATABASE IF EXISTS campus_residence_pro;
CREATE DATABASE campus_residence_pro CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE campus_residence_pro;

-- =============================================
-- CORE TABLES
-- =============================================

-- Residence Halls Table
DROP TABLE IF EXISTS `residence_hall`;
CREATE TABLE `residence_hall` (
  `hall_id` int(10) NOT NULL AUTO_INCREMENT,
  `hall_name` varchar(255) NOT NULL,
  `address` text,
  `total_rooms` int DEFAULT 0,
  `occupied_rooms` int DEFAULT 0,
  `monthly_rate` decimal(10,2) DEFAULT 0.00,
  `amenities` text,
  `contact_phone` varchar(20),
  `contact_email` varchar(255),
  `is_active` tinyint(1) DEFAULT 1,
  `created_at` timestamp DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`hall_id`),
  UNIQUE KEY `unique_hall_name` (`hall_name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Rooms Table
DROP TABLE IF EXISTS `room`;
CREATE TABLE `room` (
  `room_id` int NOT NULL AUTO_INCREMENT,
  `hall_id` int NOT NULL,
  `room_number` varchar(20) NOT NULL,
  `floor_number` int,
  `room_type` enum('single', 'double', 'triple', 'quad', 'suite') DEFAULT 'single',
  `is_occupied` tinyint(1) DEFAULT 0,
  `monthly_rate` decimal(10,2),
  `amenities` text,
  `max_capacity` int DEFAULT 1,
  `is_maintenance_required` tinyint(1) DEFAULT 0,
  `created_at` timestamp DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`room_id`),
  KEY `hall_id` (`hall_id`),
  UNIQUE KEY `unique_room_per_hall` (`hall_id`, `room_number`),
  FOREIGN KEY (`hall_id`) REFERENCES `residence_hall` (`hall_id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Student Residents Table
DROP TABLE IF EXISTS `student_resident`;
CREATE TABLE `student_resident` (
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
  `emergency_contact_name` varchar(255),
  `dietary_restrictions` text,
  `special_needs` text,
  `status` enum('active', 'inactive', 'suspended', 'graduated') DEFAULT 'active',
  `check_in_date` date,
  `check_out_date` date,
  `created_at` timestamp DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`resident_id`),
  KEY `hall_id` (`hall_id`),
  KEY `room_id` (`room_id`),
  KEY `status` (`status`),
  FOREIGN KEY (`hall_id`) REFERENCES `residence_hall` (`hall_id`) ON DELETE SET NULL ON UPDATE CASCADE,
  FOREIGN KEY (`room_id`) REFERENCES `room` (`room_id`) ON DELETE SET NULL ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Residence Managers Table
DROP TABLE IF EXISTS `residence_manager`;
CREATE TABLE `residence_manager` (
  `manager_id` int(10) NOT NULL AUTO_INCREMENT,
  `username` varchar(255) NOT NULL UNIQUE,
  `first_name` varchar(255) NOT NULL,
  `last_name` varchar(255) NOT NULL,
  `email` varchar(255) UNIQUE,
  `phone_number` varchar(20) NOT NULL,
  `hall_id` int(10) NOT NULL,
  `password_hash` LONGTEXT NOT NULL,
  `role` enum('manager', 'admin', 'supervisor', 'assistant') DEFAULT 'manager',
  `is_active` tinyint(1) DEFAULT 1,
  `last_login` timestamp NULL,
  `permissions` json,
  `created_at` timestamp DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`manager_id`),
  KEY `hall_id` (`hall_id`),
  KEY `role` (`role`),
  FOREIGN KEY (`hall_id`) REFERENCES `residence_hall` (`hall_id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- =============================================
-- OPERATIONAL TABLES
-- =============================================

-- Visitor Log Table
DROP TABLE IF EXISTS `visitor_log`;
CREATE TABLE `visitor_log` (
  `visitor_id` int NOT NULL AUTO_INCREMENT,
  `visitor_name` varchar(100) NOT NULL,
  `visitor_phone` varchar(20),
  `visitor_email` varchar(255),
  `visitor_id_number` varchar(50),
  `resident_id` varchar(255) NOT NULL,
  `check_in_time` datetime NOT NULL,
  `check_out_time` datetime NULL,
  `purpose` varchar(255),
  `vehicle_plate` varchar(20),
  `status` enum('checked_in', 'checked_out', 'expired', 'cancelled') DEFAULT 'checked_in',
  `notes` text,
  `created_at` timestamp DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`visitor_id`),
  KEY `resident_id` (`resident_id`),
  KEY `status` (`status`),
  KEY `check_in_time` (`check_in_time`),
  FOREIGN KEY (`resident_id`) REFERENCES `student_resident` (`resident_id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Room Booking Table
DROP TABLE IF EXISTS `room_booking`;
CREATE TABLE `room_booking` (
  `booking_id` int NOT NULL AUTO_INCREMENT,
  `resident_id` varchar(255) NOT NULL,
  `room_id` int NOT NULL,
  `booking_type` enum('permanent', 'temporary', 'event', 'maintenance') DEFAULT 'permanent',
  `start_date` date NOT NULL,
  `end_date` date,
  `booking_status` enum('pending', 'confirmed', 'cancelled', 'completed', 'expired') DEFAULT 'pending',
  `special_requirements` text,
  `booking_notes` text,
  `created_by` int(10),
  `created_at` timestamp DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`booking_id`),
  KEY `resident_id` (`resident_id`),
  KEY `room_id` (`room_id`),
  KEY `booking_status` (`booking_status`),
  KEY `start_date` (`start_date`),
  FOREIGN KEY (`resident_id`) REFERENCES `student_resident` (`resident_id`) ON DELETE CASCADE ON UPDATE CASCADE,
  FOREIGN KEY (`room_id`) REFERENCES `room` (`room_id`) ON DELETE CASCADE ON UPDATE CASCADE,
  FOREIGN KEY (`created_by`) REFERENCES `residence_manager` (`manager_id`) ON DELETE SET NULL ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Payment Records Table
DROP TABLE IF EXISTS `payment_record`;
CREATE TABLE `payment_record` (
  `payment_id` int NOT NULL AUTO_INCREMENT,
  `resident_id` varchar(255) NOT NULL,
  `amount` decimal(10,2) NOT NULL,
  `payment_type` enum('rent', 'deposit', 'fine', 'maintenance', 'late_fee', 'other') NOT NULL,
  `payment_method` enum('cash', 'card', 'bank_transfer', 'online', 'check') NOT NULL,
  `payment_date` date NOT NULL,
  `due_date` date,
  `status` enum('pending', 'completed', 'failed', 'refunded', 'cancelled') DEFAULT 'pending',
  `transaction_id` varchar(255),
  `reference_number` varchar(100),
  `notes` text,
  `processed_by` int(10),
  `created_at` timestamp DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`payment_id`),
  KEY `resident_id` (`resident_id`),
  KEY `payment_type` (`payment_type`),
  KEY `status` (`status`),
  KEY `payment_date` (`payment_date`),
  FOREIGN KEY (`resident_id`) REFERENCES `student_resident` (`resident_id`) ON DELETE CASCADE ON UPDATE CASCADE,
  FOREIGN KEY (`processed_by`) REFERENCES `residence_manager` (`manager_id`) ON DELETE SET NULL ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- =============================================
-- ADDITIONAL FEATURE TABLES
-- =============================================

-- Maintenance Requests Table
DROP TABLE IF EXISTS `maintenance_request`;
CREATE TABLE `maintenance_request` (
  `request_id` int NOT NULL AUTO_INCREMENT,
  `resident_id` varchar(255),
  `room_id` int,
  `request_type` enum('plumbing', 'electrical', 'hvac', 'furniture', 'cleaning', 'other') NOT NULL,
  `priority` enum('low', 'medium', 'high', 'urgent') DEFAULT 'medium',
  `description` text NOT NULL,
  `status` enum('pending', 'assigned', 'in_progress', 'completed', 'cancelled') DEFAULT 'pending',
  `assigned_to` varchar(255),
  `estimated_cost` decimal(10,2),
  `actual_cost` decimal(10,2),
  `requested_date` date NOT NULL,
  `completed_date` date,
  `notes` text,
  `created_at` timestamp DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`request_id`),
  KEY `resident_id` (`resident_id`),
  KEY `room_id` (`room_id`),
  KEY `status` (`status`),
  KEY `priority` (`priority`),
  FOREIGN KEY (`resident_id`) REFERENCES `student_resident` (`resident_id`) ON DELETE SET NULL ON UPDATE CASCADE,
  FOREIGN KEY (`room_id`) REFERENCES `room` (`room_id`) ON DELETE SET NULL ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Announcements Table
DROP TABLE IF EXISTS `announcement`;
CREATE TABLE `announcement` (
  `announcement_id` int NOT NULL AUTO_INCREMENT,
  `title` varchar(255) NOT NULL,
  `content` text NOT NULL,
  `announcement_type` enum('general', 'maintenance', 'event', 'emergency', 'policy') DEFAULT 'general',
  `priority` enum('low', 'medium', 'high') DEFAULT 'medium',
  `target_audience` enum('all', 'residents', 'managers', 'specific_hall') DEFAULT 'all',
  `target_hall_id` int,
  `is_active` tinyint(1) DEFAULT 1,
  `start_date` datetime,
  `end_date` datetime,
  `created_by` int(10) NOT NULL,
  `created_at` timestamp DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`announcement_id`),
  KEY `announcement_type` (`announcement_type`),
  KEY `is_active` (`is_active`),
  KEY `created_by` (`created_by`),
  FOREIGN KEY (`target_hall_id`) REFERENCES `residence_hall` (`hall_id`) ON DELETE SET NULL ON UPDATE CASCADE,
  FOREIGN KEY (`created_by`) REFERENCES `residence_manager` (`manager_id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- =============================================
-- SAMPLE DATA
-- =============================================

-- Insert sample residence halls
INSERT INTO `residence_hall` VALUES 
(1, 'University Tower A', '123 University Ave, Campus', 50, 35, 1200.00, 'WiFi, Laundry, Study Room, Gym', '+1-555-0101', 'tower-a@university.edu', 1, NOW(), NOW()),
(2, 'Campus Commons', '456 Student Blvd, Campus', 40, 28, 1100.00, 'WiFi, Laundry, Common Area, Kitchen', '+1-555-0102', 'commons@university.edu', 1, NOW(), NOW()),
(3, 'Graduate Hall', '789 Academic St, Campus', 30, 22, 1400.00, 'WiFi, Laundry, Study Room, Private Bath', '+1-555-0103', 'graduate@university.edu', 1, NOW(), NOW()),
(4, 'International House', '321 Global Way, Campus', 25, 18, 1300.00, 'WiFi, Laundry, Cultural Center, Kitchen', '+1-555-0104', 'international@university.edu', 1, NOW(), NOW()),
(5, 'Freshman Dorm', '654 First Year Lane, Campus', 60, 45, 900.00, 'WiFi, Laundry, Study Hall, Cafeteria', '+1-555-0105', 'freshman@university.edu', 1, NOW(), NOW());

-- Insert sample rooms
INSERT INTO `room` VALUES 
(1, 1, '101A', 1, 'double', 1, 1200.00, 'WiFi, AC, Shared Bath', 2, 0, NOW()),
(2, 1, '101B', 1, 'double', 1, 1200.00, 'WiFi, AC, Shared Bath', 2, 0, NOW()),
(3, 1, '102A', 1, 'single', 0, 1000.00, 'WiFi, AC, Shared Bath', 1, 0, NOW()),
(4, 2, '201A', 2, 'triple', 1, 1100.00, 'WiFi, AC, Private Bath', 3, 0, NOW()),
(5, 2, '201B', 2, 'double', 0, 1100.00, 'WiFi, AC, Private Bath', 2, 0, NOW()),
(6, 3, '301A', 3, 'single', 1, 1400.00, 'WiFi, AC, Private Bath, Kitchenette', 1, 0, NOW()),
(7, 4, '401A', 4, 'double', 1, 1300.00, 'WiFi, AC, Shared Bath, Cultural Center Access', 2, 0, NOW()),
(8, 5, '501A', 5, 'quad', 1, 900.00, 'WiFi, AC, Shared Bath, Study Area', 4, 0, NOW());

-- Insert sample residence managers
INSERT INTO `residence_manager` VALUES 
(1, 'admin_smith', 'John', 'Smith', 'john.smith@university.edu', '+1-555-1001', 1, '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/8QzQK2O', 'admin', 1, NULL, '{"all_permissions": true}', NOW(), NOW()),
(2, 'manager_jones', 'Sarah', 'Jones', 'sarah.jones@university.edu', '+1-555-1002', 2, '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/8QzQK2O', 'manager', 1, NULL, '{"manage_residents": true, "view_reports": true}', NOW(), NOW()),
(3, 'supervisor_brown', 'Michael', 'Brown', 'michael.brown@university.edu', '+1-555-1003', 3, '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/8QzQK2O', 'supervisor', 1, NULL, '{"manage_residents": true, "manage_maintenance": true}', NOW(), NOW());

-- Insert sample student residents
INSERT INTO `student_resident` VALUES 
('RES001', 'Alex', 'Johnson', 'alex.johnson@university.edu', '+1-555-2001', 'Computer Science', '2024', '2024-08-15', 1, 1, '+1-555-2002', 'Jane Johnson', 'Vegetarian', 'Wheelchair accessible room needed', 'active', '2024-08-15', NULL, NOW(), NOW()),
('RES002', 'Maria', 'Garcia', 'maria.garcia@university.edu', '+1-555-2003', 'Engineering', '2024', '2024-08-16', 1, 2, '+1-555-2004', 'Carlos Garcia', 'No restrictions', 'None', 'active', '2024-08-16', NULL, NOW(), NOW()),
('RES003', 'David', 'Chen', 'david.chen@university.edu', '+1-555-2005', 'Business', '2023', '2024-08-17', 2, 4, '+1-555-2006', 'Linda Chen', 'Gluten-free', 'None', 'active', '2024-08-17', NULL, NOW(), NOW()),
('RES004', 'Emma', 'Wilson', 'emma.wilson@university.edu', '+1-555-2007', 'Medicine', '2024', '2024-08-18', 3, 6, '+1-555-2008', 'Robert Wilson', 'No restrictions', 'None', 'active', '2024-08-18', NULL, NOW(), NOW()),
('RES005', 'Ahmed', 'Hassan', 'ahmed.hassan@university.edu', '+1-555-2009', 'Computer Science', '2024', '2024-08-19', 4, 7, '+1-555-2010', 'Fatima Hassan', 'Halal diet', 'None', 'active', '2024-08-19', NULL, NOW(), NOW());

-- Insert sample visitor logs
INSERT INTO `visitor_log` VALUES 
(1, 'John Smith', '+1-555-3001', 'john.smith@email.com', 'DL123456', 'RES001', '2024-12-01 14:30:00', '2024-12-01 16:45:00', 'Family visit', 'ABC-123', 'checked_out', 'Father visiting for weekend', NOW()),
(2, 'Sarah Johnson', '+1-555-3002', 'sarah.j@email.com', 'DL789012', 'RES002', '2024-12-01 18:00:00', NULL, 'Study group', NULL, 'checked_in', 'Study partner', NOW()),
(3, 'Mike Davis', '+1-555-3003', 'mike.davis@email.com', 'DL345678', 'RES003', '2024-12-02 10:15:00', '2024-12-02 12:30:00', 'Project meeting', 'XYZ-789', 'checked_out', 'Group project discussion', NOW());

-- Insert sample room bookings
INSERT INTO `room_booking` VALUES 
(1, 'RES001', 1, 'permanent', '2024-08-15', NULL, 'confirmed', 'Wheelchair accessible room', 'Permanent residence assignment', 1, NOW(), NOW()),
(2, 'RES002', 2, 'permanent', '2024-08-16', NULL, 'confirmed', 'Standard room requirements', 'Permanent residence assignment', 1, NOW(), NOW()),
(3, 'RES003', 4, 'permanent', '2024-08-17', NULL, 'confirmed', 'Triple occupancy room', 'Permanent residence assignment', 2, NOW(), NOW()),
(4, 'RES004', 6, 'permanent', '2024-08-18', NULL, 'confirmed', 'Single occupancy with kitchenette', 'Permanent residence assignment', 3, NOW(), NOW()),
(5, 'RES005', 7, 'permanent', '2024-08-19', NULL, 'confirmed', 'Cultural center access needed', 'Permanent residence assignment', 1, NOW(), NOW());

-- Insert sample payment records
INSERT INTO `payment_record` VALUES 
(1, 'RES001', 1200.00, 'rent', 'online', '2024-12-01', '2024-12-01', 'completed', 'TXN001234', 'PAY001', 'Monthly rent payment', 1, NOW(), NOW()),
(2, 'RES002', 1200.00, 'rent', 'bank_transfer', '2024-12-01', '2024-12-01', 'completed', 'TXN001235', 'PAY002', 'Monthly rent payment', 1, NOW(), NOW()),
(3, 'RES003', 1100.00, 'rent', 'card', '2024-12-01', '2024-12-01', 'completed', 'TXN001236', 'PAY003', 'Monthly rent payment', 2, NOW(), NOW()),
(4, 'RES004', 1400.00, 'rent', 'online', '2024-12-01', '2024-12-01', 'completed', 'TXN001237', 'PAY004', 'Monthly rent payment', 3, NOW(), NOW()),
(5, 'RES005', 1300.00, 'rent', 'bank_transfer', '2024-12-01', '2024-12-01', 'completed', 'TXN001238', 'PAY005', 'Monthly rent payment', 1, NOW(), NOW());

-- Insert sample maintenance requests
INSERT INTO `maintenance_request` VALUES 
(1, 'RES001', 1, 'plumbing', 'medium', 'Shower drain is clogged and water is backing up', 'pending', 'Maintenance Team A', 50.00, NULL, '2024-12-01', NULL, 'Reported by resident', NOW(), NOW()),
(2, 'RES002', 2, 'electrical', 'high', 'Power outlet in room is not working', 'in_progress', 'Electrician Mike', 75.00, NULL, '2024-12-01', NULL, 'Safety issue - needs immediate attention', NOW(), NOW()),
(3, NULL, 3, 'cleaning', 'low', 'Room needs deep cleaning after previous resident', 'completed', 'Cleaning Staff', 30.00, 25.00, '2024-11-30', '2024-12-01', 'Room ready for new resident', NOW(), NOW());

-- Insert sample announcements
INSERT INTO `announcement` VALUES 
(1, 'Winter Break Housing', 'Residence halls will remain open during winter break. Please register if you plan to stay.', 'general', 'medium', 'residents', NULL, 1, '2024-12-01 00:00:00', '2024-12-15 23:59:59', 1, NOW(), NOW()),
(2, 'Maintenance Schedule', 'Scheduled maintenance for Tower A elevators on Dec 5th, 9 AM - 12 PM', 'maintenance', 'medium', 'specific_hall', 1, 1, '2024-12-01 00:00:00', '2024-12-05 23:59:59', 1, NOW(), NOW()),
(3, 'Fire Drill Notice', 'Mandatory fire drill for all residents on Dec 3rd at 2 PM', 'emergency', 'high', 'all', NULL, 1, '2024-12-01 00:00:00', '2024-12-03 23:59:59', 1, NOW(), NOW());

-- =============================================
-- INDEXES FOR PERFORMANCE
-- =============================================

-- Additional indexes for better query performance
CREATE INDEX idx_student_resident_status ON student_resident(status);
CREATE INDEX idx_visitor_log_checkin ON visitor_log(check_in_time);
CREATE INDEX idx_payment_record_date ON payment_record(payment_date);
CREATE INDEX idx_maintenance_request_status ON maintenance_request(status);
CREATE INDEX idx_room_booking_dates ON room_booking(start_date, end_date);

-- =============================================
-- VIEWS FOR COMMON QUERIES
-- =============================================

-- View for resident summary with room and hall info
CREATE VIEW resident_summary AS
SELECT 
    sr.resident_id,
    CONCAT(sr.first_name, ' ', sr.last_name) as full_name,
    sr.email,
    sr.phone_number,
    sr.department,
    sr.academic_year,
    sr.status,
    rh.hall_name,
    r.room_number,
    r.room_type,
    sr.check_in_date,
    sr.created_at
FROM student_resident sr
LEFT JOIN residence_hall rh ON sr.hall_id = rh.hall_id
LEFT JOIN room r ON sr.room_id = r.room_id;

-- View for occupancy statistics
CREATE VIEW occupancy_stats AS
SELECT 
    rh.hall_id,
    rh.hall_name,
    rh.total_rooms,
    COUNT(sr.resident_id) as occupied_rooms,
    ROUND((COUNT(sr.resident_id) / rh.total_rooms) * 100, 2) as occupancy_percentage,
    rh.monthly_rate
FROM residence_hall rh
LEFT JOIN student_resident sr ON rh.hall_id = sr.hall_id AND sr.status = 'active'
GROUP BY rh.hall_id, rh.hall_name, rh.total_rooms, rh.monthly_rate;

-- View for payment summary
CREATE VIEW payment_summary AS
SELECT 
    sr.resident_id,
    CONCAT(sr.first_name, ' ', sr.last_name) as resident_name,
    pr.payment_type,
    SUM(pr.amount) as total_amount,
    COUNT(pr.payment_id) as payment_count,
    MAX(pr.payment_date) as last_payment_date
FROM student_resident sr
LEFT JOIN payment_record pr ON sr.resident_id = pr.resident_id
GROUP BY sr.resident_id, sr.first_name, sr.last_name, pr.payment_type;

-- =============================================
-- STORED PROCEDURES
-- =============================================

-- Procedure to check room availability
DELIMITER $$
CREATE PROCEDURE CheckRoomAvailability(IN room_id INT, IN start_date DATE, IN end_date DATE)
BEGIN
    SELECT 
        r.room_id,
        r.room_number,
        r.room_type,
        r.is_occupied,
        CASE 
            WHEN r.is_occupied = 0 THEN 'Available'
            WHEN EXISTS (
                SELECT 1 FROM room_booking rb 
                WHERE rb.room_id = r.room_id 
                AND rb.booking_status IN ('confirmed', 'pending')
                AND (start_date BETWEEN rb.start_date AND COALESCE(rb.end_date, '2099-12-31'))
                OR (end_date BETWEEN rb.start_date AND COALESCE(rb.end_date, '2099-12-31'))
                OR (start_date <= rb.start_date AND COALESCE(end_date, '2099-12-31') >= rb.start_date)
            ) THEN 'Booked'
            ELSE 'Available'
        END as availability_status
    FROM room r
    WHERE r.room_id = room_id;
END$$
DELIMITER ;

-- Procedure to get resident dashboard data
DELIMITER $$
CREATE PROCEDURE GetResidentDashboard(IN resident_id VARCHAR(255))
BEGIN
    -- Resident basic info
    SELECT * FROM resident_summary WHERE resident_id = resident_id;
    
    -- Recent payments
    SELECT * FROM payment_record 
    WHERE resident_id = resident_id 
    ORDER BY payment_date DESC 
    LIMIT 5;
    
    -- Recent visitors
    SELECT * FROM visitor_log 
    WHERE resident_id = resident_id 
    ORDER BY check_in_time DESC 
    LIMIT 5;
    
    -- Maintenance requests
    SELECT * FROM maintenance_request 
    WHERE resident_id = resident_id 
    ORDER BY requested_date DESC 
    LIMIT 5;
END$$
DELIMITER ;

-- =============================================
-- TRIGGERS
-- =============================================

-- Trigger to update room occupancy when resident is assigned
DELIMITER $$
CREATE TRIGGER update_room_occupancy_after_resident_insert
AFTER INSERT ON student_resident
FOR EACH ROW
BEGIN
    IF NEW.room_id IS NOT NULL THEN
        UPDATE room SET is_occupied = 1 WHERE room_id = NEW.room_id;
        UPDATE residence_hall SET occupied_rooms = occupied_rooms + 1 WHERE hall_id = NEW.hall_id;
    END IF;
END$$
DELIMITER ;

-- Trigger to update room occupancy when resident is removed
DELIMITER $$
CREATE TRIGGER update_room_occupancy_after_resident_delete
AFTER DELETE ON student_resident
FOR EACH ROW
BEGIN
    IF OLD.room_id IS NOT NULL THEN
        UPDATE room SET is_occupied = 0 WHERE room_id = OLD.room_id;
        UPDATE residence_hall SET occupied_rooms = occupied_rooms - 1 WHERE hall_id = OLD.hall_id;
    END IF;
END$$
DELIMITER ;

-- Trigger to auto-checkout expired visitors
DELIMITER $$
CREATE TRIGGER auto_checkout_expired_visitors
BEFORE INSERT ON visitor_log
FOR EACH ROW
BEGIN
    -- Check for visitors who have been checked in for more than 24 hours
    UPDATE visitor_log 
    SET status = 'expired', check_out_time = NOW()
    WHERE status = 'checked_in' 
    AND check_in_time < DATE_SUB(NOW(), INTERVAL 24 HOUR);
END$$
DELIMITER ;

-- =============================================
-- FUNCTIONS
-- =============================================

-- Function to calculate room availability percentage
DELIMITER $$
CREATE FUNCTION CalculateOccupancyRate(hall_id INT)
RETURNS DECIMAL(5,2)
READS SQL DATA
DETERMINISTIC
BEGIN
    DECLARE total_rooms INT DEFAULT 0;
    DECLARE occupied_rooms INT DEFAULT 0;
    DECLARE occupancy_rate DECIMAL(5,2) DEFAULT 0.00;
    
    SELECT total_rooms INTO total_rooms
    FROM residence_hall 
    WHERE residence_hall.hall_id = hall_id;
    
    SELECT COUNT(*) INTO occupied_rooms
    FROM student_resident sr
    WHERE sr.hall_id = hall_id AND sr.status = 'active';
    
    IF total_rooms > 0 THEN
        SET occupancy_rate = (occupied_rooms / total_rooms) * 100;
    END IF;
    
    RETURN occupancy_rate;
END$$
DELIMITER ;

-- Function to check if resident has outstanding payments
DELIMITER $$
CREATE FUNCTION HasOutstandingPayments(resident_id VARCHAR(255))
RETURNS BOOLEAN
READS SQL DATA
DETERMINISTIC
BEGIN
    DECLARE outstanding_count INT DEFAULT 0;
    
    SELECT COUNT(*) INTO outstanding_count
    FROM payment_record 
    WHERE payment_record.resident_id = resident_id 
    AND payment_record.status = 'pending'
    AND payment_record.due_date < CURDATE();
    
    RETURN outstanding_count > 0;
END$$
DELIMITER ;

-- =============================================
-- SAMPLE QUERIES FOR TESTING
-- =============================================

-- Query 1: Get all active residents with their room and hall information
-- SELECT * FROM resident_summary WHERE status = 'active';

-- Query 2: Get occupancy statistics for all halls
-- SELECT * FROM occupancy_stats ORDER BY occupancy_percentage DESC;

-- Query 3: Get residents with outstanding payments
-- SELECT rs.*, ps.total_amount, ps.last_payment_date
-- FROM resident_summary rs
-- JOIN payment_summary ps ON rs.resident_id = ps.resident_id
-- WHERE HasOutstandingPayments(rs.resident_id) = TRUE;

-- Query 4: Get maintenance requests by priority
-- SELECT mr.*, rs.full_name, r.room_number, rh.hall_name
-- FROM maintenance_request mr
-- LEFT JOIN resident_summary rs ON mr.resident_id = rs.resident_id
-- LEFT JOIN room r ON mr.room_id = r.room_id
-- LEFT JOIN residence_hall rh ON r.hall_id = rh.hall_id
-- ORDER BY 
--     CASE mr.priority 
--         WHEN 'urgent' THEN 1 
--         WHEN 'high' THEN 2 
--         WHEN 'medium' THEN 3 
--         WHEN 'low' THEN 4 
--     END;

-- Query 5: Get visitor statistics for the last 30 days
-- SELECT 
--     DATE(check_in_time) as visit_date,
--     COUNT(*) as visitor_count,
--     COUNT(CASE WHEN status = 'checked_out' THEN 1 END) as completed_visits
-- FROM visitor_log 
-- WHERE check_in_time >= DATE_SUB(NOW(), INTERVAL 30 DAY)
-- GROUP BY DATE(check_in_time)
-- ORDER BY visit_date DESC;

-- =============================================
-- END OF SCHEMA
-- =============================================

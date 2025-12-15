CREATE TABLE `departments` (
  `departmentID` int PRIMARY KEY AUTO_INCREMENT,
  `name` varchar(255)
);

CREATE TABLE `doctors` (
  `doctorID` int PRIMARY KEY AUTO_INCREMENT,
  `name` varchar(255),
  `role` varchar(255),
  `specialization` varchar(255),
  `departmentID` int
);

CREATE TABLE `patients` (
  `patientID` int PRIMARY KEY AUTO_INCREMENT,
  `name` varchar(255),
  `date_of_birth` date,
  `gender` varchar(255),
  `phone` varchar(255)
);

CREATE TABLE `appointments` (
  `appointmentID` int PRIMARY KEY AUTO_INCREMENT,
  `patientID` int,
  `doctorID` int,
  `appointmentTime` datetime,
  `status` varchar(255)
);

CREATE TABLE `prescriptions` (
  `prescriptionID` int PRIMARY KEY AUTO_INCREMENT,
  `appointmentID` int,
  `medicine` varchar(255),
  `dosage` varchar(255)
);

CREATE TABLE `labreports` (
  `lab_report_id` int PRIMARY KEY AUTO_INCREMENT,
  `appointmentID` int,
  `report_data` text,
  `created_at` datetime
);

CREATE TABLE `bill` (
  `bill_ID` int PRIMARY KEY AUTO_INCREMENT,
  `appointmentID` int,
  `amount` decimal,
  `paid` boolean,
  `bill_date` datetime
);

ALTER TABLE `doctors` ADD FOREIGN KEY (`departmentID`) REFERENCES `departments` (`departmentID`);

ALTER TABLE `appointments` ADD FOREIGN KEY (`patientID`) REFERENCES `patients` (`patientID`);

ALTER TABLE `appointments` ADD FOREIGN KEY (`doctorID`) REFERENCES `doctors` (`doctorID`);

ALTER TABLE `prescriptions` ADD FOREIGN KEY (`appointmentID`) REFERENCES `appointments` (`appointmentID`);

ALTER TABLE `labreports` ADD FOREIGN KEY (`appointmentID`) REFERENCES `appointments` (`appointmentID`);

ALTER TABLE `bill` ADD FOREIGN KEY (`appointmentID`) REFERENCES `appointments` (`appointmentID`);

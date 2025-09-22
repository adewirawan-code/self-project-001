-- MySQL dump 10.13  Distrib 8.4.6, for Linux (x86_64)
--
-- Host: localhost    Database: code321
-- ------------------------------------------------------
-- Server version	8.4.6-0ubuntu0.25.04.1

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `audit_logs`
--

DROP TABLE IF EXISTS `audit_logs`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `audit_logs` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `action` varchar(50) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL,
  `table_name` varchar(50) NOT NULL,
  `record_id` int NOT NULL,
  `old_values` text,
  `new_values` text,
  `ip_address` varchar(45) DEFAULT NULL,
  `user_agent` text,
  `timestamp` datetime DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `audit_logs_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `tUser` (`userid`)
) ENGINE=InnoDB AUTO_INCREMENT=41 DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `audit_logs`
--

LOCK TABLES `audit_logs` WRITE;
/*!40000 ALTER TABLE `audit_logs` DISABLE KEYS */;
INSERT INTO `audit_logs` VALUES (1,2,'UPDATE','tUser',10,'{\'username\': \'Cat\', \'email\': \'cat@example.com\', \'first_name\': None, \'last_name\': None, \'roleid\': 1, \'is_active\': False}','{\'username\': \'Cat\', \'email\': \'cat@example.com\', \'first_name\': \'\', \'last_name\': \'\', \'roleid\': 1, \'is_active\': True}','192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-02 08:00:43'),(2,2,'UPDATE','tUser',9,'{\'username\': \'Anwar\', \'email\': \'anwar@example.com\', \'first_name\': None, \'last_name\': None, \'roleid\': 1, \'is_active\': False}','{\'username\': \'Anwar\', \'email\': \'anwar@example.com\', \'first_name\': \'\', \'last_name\': \'\', \'roleid\': 1, \'is_active\': True}','192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-02 08:01:03'),(3,9,'UPDATE','tUser',9,'{\'username\': \'Anwar\', \'email\': \'anwar@example.com\', \'first_name\': \'\', \'last_name\': \'\', \'roleid\': 1, \'is_active\': True}','{\'username\': \'Anwar\', \'email\': \'anwar@example.com\', \'first_name\': \'Anwar Sadat\', \'last_name\': \'\', \'roleid\': 1, \'is_active\': True}','192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-02 08:06:03'),(4,2,'CREATE','tUser',13,NULL,'{\'username\': \'saddam\', \'email\': \'saddam@iraq.ir\', \'roleid\': 2}','192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-02 09:56:00'),(5,2,'DELETE','tUser',8,'{\'username\': \'Olga\', \'email\': \'olga@sepaturoda.com\', \'first_name\': \'Olga Sang Sepatu\', \'last_name\': \'Roda Queen\', \'roleid\': 2}',NULL,'192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-02 09:57:34'),(6,2,'DELETE','tUser',8,'{\'username\': \'Olga\', \'email\': \'olga@sepaturoda.com\', \'first_name\': \'Olga Sang Sepatu\', \'last_name\': \'Roda Queen\', \'roleid\': 2}',NULL,'192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-02 09:57:38'),(7,2,'DELETE','tUser',1,'{\'username\': \'testadmin\', \'email\': \'admin@example.com\', \'first_name\': None, \'last_name\': None, \'roleid\': 1}',NULL,'192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-03 07:00:16'),(8,2,'DELETE','tUser',1,'{\'username\': \'testadmin\', \'email\': \'admin@example.com\', \'first_name\': None, \'last_name\': None, \'roleid\': 1}',NULL,'192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-03 07:00:19'),(9,2,'UPDATE','tUser',1,'{\'username\': \'testadmin\', \'email\': \'admin@example.com\', \'first_name\': None, \'last_name\': None, \'roleid\': 1, \'is_active\': False}','{\'username\': \'testadmin\', \'email\': \'admin@example.com\', \'first_name\': \'\', \'last_name\': \'\', \'roleid\': 1, \'is_active\': True}','192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-03 07:23:34'),(10,2,'DELETE','tUser',1,'{\'username\': \'testadmin\', \'email\': \'admin@example.com\', \'first_name\': \'\', \'last_name\': \'\', \'roleid\': 1}',NULL,'192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-03 07:23:38'),(11,2,'DELETE','tUser',1,'{\'username\': \'testadmin\', \'email\': \'admin@example.com\', \'first_name\': \'\', \'last_name\': \'\', \'roleid\': 1}',NULL,'192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-03 07:27:40'),(12,2,'DELETE','tUser',1,'{\'username\': \'testadmin\', \'email\': \'admin@example.com\', \'first_name\': \'\', \'last_name\': \'\', \'roleid\': 1}',NULL,'192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-03 07:27:43'),(13,2,'DELETE','tUser',1,'{\'username\': \'testadmin\', \'email\': \'admin@example.com\', \'first_name\': \'\', \'last_name\': \'\', \'roleid\': 1}',NULL,'192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-03 07:28:30'),(14,2,'DELETE','tUser',1,'{\'username\': \'testadmin\', \'email\': \'admin@example.com\', \'first_name\': \'\', \'last_name\': \'\', \'roleid\': 1}',NULL,'192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-03 07:29:12'),(15,2,'DELETE','tUser',1,'{\'username\': \'testadmin\', \'email\': \'admin@example.com\', \'first_name\': \'\', \'last_name\': \'\', \'roleid\': 1}',NULL,'192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-03 07:32:29'),(16,2,'DELETE','tUser',1,'{\'username\': \'testadmin\', \'email\': \'admin@example.com\', \'first_name\': \'\', \'last_name\': \'\', \'roleid\': 1}',NULL,'192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-03 07:34:04'),(17,2,'DELETE','tUser',1,'{\'username\': \'testadmin\', \'email\': \'admin@example.com\', \'first_name\': \'\', \'last_name\': \'\', \'roleid\': 1}',NULL,'192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-03 07:45:00'),(18,2,'DELETE','tUser',1,'{\'username\': \'testadmin\', \'email\': \'admin@example.com\', \'first_name\': \'\', \'last_name\': \'\', \'roleid\': 1}',NULL,'192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-03 08:13:45'),(19,2,'DELETE','tUser',1,'{\'username\': \'testadmin\', \'email\': \'admin@example.com\', \'first_name\': \'\', \'last_name\': \'\', \'roleid\': 1}',NULL,'192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-03 08:14:21'),(20,2,'DELETE','tUser',1,'{\'username\': \'testadmin\', \'email\': \'admin@example.com\', \'first_name\': \'\', \'last_name\': \'\', \'roleid\': 1}',NULL,'192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-03 08:15:11'),(21,2,'DELETE','tUser',1,'{\'username\': \'testadmin\', \'email\': \'admin@example.com\', \'first_name\': \'\', \'last_name\': \'\', \'roleid\': 1}',NULL,'192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-03 08:16:29'),(22,2,'DELETE','tUser',11,'{\'username\': \'Dojo\', \'email\': \'dojo@cat.com\', \'first_name\': \'Dojo\', \'last_name\': \'Cat\', \'roleid\': 1}',NULL,'192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-03 08:20:40'),(23,2,'DELETE','tUser',12,'{\'username\': \'cek\', \'email\': \'cek@hjsd.com\', \'first_name\': \'cek\', \'last_name\': \'cek\', \'roleid\': 4}',NULL,'192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-03 09:21:56'),(24,2,'HARD_DELETE','tUser',1,'{\'username\': \'testadmin\', \'email\': \'admin@example.com\', \'is_active\': False}',NULL,'192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-03 10:16:44'),(25,2,'DEACTIVATE','tUser',13,'{\'is_active\': True}','{\'is_active\': False}','192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-03 10:18:09'),(26,2,'UPDATE','tUser',13,'{\'username\': \'saddam\', \'email\': \'saddam@iraq.ir\', \'first_name\': \'Saddam\', \'last_name\': \'Hussein\', \'roleid\': 2, \'is_active\': False}','{\'username\': \'saddam\', \'email\': \'saddam@iraq.ir\', \'first_name\': \'Saddam\', \'last_name\': \'Hussein\', \'roleid\': 2, \'is_active\': True}','192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-03 10:18:51'),(27,2,'DEACTIVATE','tUser',10,'{\'is_active\': True}','{\'is_active\': False}','192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-04 07:00:19'),(28,2,'HARD_DELETE','tUser',10,'{\'username\': \'Cat\', \'email\': \'cat@example.com\', \'is_active\': False}',NULL,'192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-04 07:00:27'),(29,2,'UPDATE_ROLE_PERMISSIONS','role_permissions',3,'{\'permissions\': []}','{\'permissions\': [11]}','192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-04 07:41:27'),(30,2,'UPDATE','tUser',12,'{\'username\': \'cek\', \'email\': \'cek@hjsd.com\', \'first_name\': \'cek\', \'last_name\': \'cek\', \'roleid\': 4, \'is_active\': False}','{\'username\': \'cek\', \'email\': \'cek@hjsd.com\', \'first_name\': \'cek\', \'last_name\': \'cek\', \'roleid\': 4, \'is_active\': True}','192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-04 07:43:27'),(31,2,'UPDATE_ROLE_PERMISSIONS','role_permissions',3,'{\'permissions\': [11]}','{\'permissions\': []}','192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-04 07:44:17'),(32,2,'UPDATE_ROLE_PERMISSIONS','role_permissions',4,'{\'permissions\': []}','{\'permissions\': [11]}','192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-04 07:44:23'),(33,2,'UPDATE_ROLE_PERMISSIONS','role_permissions',4,'{\'permissions\': [11]}','{\'permissions\': [2, 11]}','192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-04 07:45:06'),(34,2,'CREATE','tUser',14,NULL,'{\'username\': \'Roni\', \'email\': \'Roni@roni.com\', \'roleid\': 4}','192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-08 03:51:11'),(35,2,'UPDATE_ROLE_PERMISSIONS','role_permissions',4,'{\'permissions\': [2, 11]}','{\'permissions\': []}','192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-08 08:35:13'),(36,2,'CREATE','tUser',15,NULL,'{\'username\': \'jack\', \'email\': \'jack@sparrow.co.id\', \'roleid\': 1}','192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-11 09:23:12'),(37,2,'UPDATE_ROLE_PERMISSIONS','role_permissions',4,'{\'permissions\': []}','{\'permissions\': [12]}','192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-12 07:37:21'),(38,2,'UPDATE_ROLE_PERMISSIONS','role_permissions',4,'{\'permissions\': [12]}','{\'permissions\': [12, 14]}','192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-12 07:37:50'),(39,2,'UPDATE_ROLE_PERMISSIONS','role_permissions',4,'{\'permissions\': [12, 14]}','{\'permissions\': [12, 13, 14]}','192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36','2025-09-14 00:53:08'),(40,14,'CREATE','bank_registered',7,NULL,'{\'user_id\': 14, \'bank_id\': 13, \'email\': \'sa@ass.com\'}','192.168.0.100','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36','2025-09-20 08:56:20');
/*!40000 ALTER TABLE `audit_logs` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `bank_available`
--

DROP TABLE IF EXISTS `bank_available`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `bank_available` (
  `bank_id` int NOT NULL,
  `bank_name` varchar(50) DEFAULT NULL,
  `is_active` int DEFAULT NULL,
  PRIMARY KEY (`bank_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `bank_available`
--

LOCK TABLES `bank_available` WRITE;
/*!40000 ALTER TABLE `bank_available` DISABLE KEYS */;
INSERT INTO `bank_available` VALUES (2,'BRI',1),(8,'Mandiri',1),(9,'BNI',1),(11,'Bank Danamon',1),(13,'Bank Permata',1),(14,'BCA',1),(22,'CIMB Niaga',1),(200,'BTN',0);
/*!40000 ALTER TABLE `bank_available` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `bank_registered`
--

DROP TABLE IF EXISTS `bank_registered`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `bank_registered` (
  `userid` int DEFAULT NULL,
  `bank_id` int DEFAULT NULL,
  `created` timestamp NULL DEFAULT NULL,
  `reg_id` int NOT NULL AUTO_INCREMENT,
  `email` varchar(100) DEFAULT NULL,
  `password` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`reg_id`),
  KEY `userid` (`userid`),
  KEY `bank_id` (`bank_id`),
  CONSTRAINT `bank_registered_ibfk_1` FOREIGN KEY (`userid`) REFERENCES `tUser` (`userid`),
  CONSTRAINT `bank_registered_ibfk_2` FOREIGN KEY (`bank_id`) REFERENCES `bank_available` (`bank_id`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `bank_registered`
--

LOCK TABLES `bank_registered` WRITE;
/*!40000 ALTER TABLE `bank_registered` DISABLE KEYS */;
INSERT INTO `bank_registered` VALUES (14,2,NULL,1,'sa@ss.com','gAAAAABozmYyw3ETUL3dGn-bD7VGsqRQGRVpJebwgdmMNIxXn6KTunvq1dOvx1Pw337q-wOlTZmajp-lBaqHLVFYM9dJ971YFA=='),(14,14,NULL,2,'ade@ade.com','gAAAAABozmapGRz6YgHh6xpMPGlu06XK9uCFYp8O3zDcYl819-TBdGKMQMi2iuqys3cAyvuoslmB3nIpTwPblAtVzCPZezQweg=='),(14,2,NULL,3,'ade@ade.com','gAAAAABozmapGRz6YgHh6xpMPGlu06XK9uCFYp8O3zDcYl819-TBdGKMQMi2iuqys3cAyvuoslmB3nIpTwPblAtVzCPZezQweg=='),(14,14,'2025-09-20 08:34:11',4,'tutu@sks.com','gAAAAABozmcDlhDV0EceB5tpyhAH3g57ewQRzm2TsmH2EQaP5bKQMShBW8fkdrkVaeHyzvS2Wcr-eafACeKNRlEF-vvk6fffxA=='),(14,9,'2025-09-20 08:34:11',5,'tutu@sks.com','gAAAAABozmcDlhDV0EceB5tpyhAH3g57ewQRzm2TsmH2EQaP5bKQMShBW8fkdrkVaeHyzvS2Wcr-eafACeKNRlEF-vvk6fffxA=='),(14,11,'2025-09-20 08:38:56',6,'jaya@pertamina.com','gAAAAABozmgg-xYibeIhvbBx9nEU36mDmw7vLg4V0OMQrU9ox5z9wTTGVMODn506uixq-eeh0XUjpHimQDqCk36fe-65ZP3Vmw=='),(14,13,'2025-09-20 08:56:20',7,'sa@ass.com','gAAAAABozmw0k-K_T6hq1331NGJdg3P3xSDSAqTuDLmCZFh-yCH-X3HlMMNVW8_nAA9b_OOVdSMGFfw_JuqL1RVVbg0xHpZjLQ==');
/*!40000 ALTER TABLE `bank_registered` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `menu_items`
--

DROP TABLE IF EXISTS `menu_items`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `menu_items` (
  `menu_id` int NOT NULL AUTO_INCREMENT,
  `menu_name` varchar(100) NOT NULL,
  `menu_url` varchar(200) DEFAULT NULL,
  `menu_icon` varchar(50) DEFAULT NULL,
  `parent_id` int DEFAULT '0',
  `display_order` int DEFAULT '0',
  `is_active` tinyint(1) DEFAULT '1',
  `permission_required` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`menu_id`)
) ENGINE=InnoDB AUTO_INCREMENT=33 DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `menu_items`
--

LOCK TABLES `menu_items` WRITE;
/*!40000 ALTER TABLE `menu_items` DISABLE KEYS */;
INSERT INTO `menu_items` VALUES (22,'Home','/','fas fa-home',0,1,1,NULL),(23,'User Management','#','fas fa-users',0,2,1,'user_read'),(24,'All Users','/admin/users','fas fa-list',23,1,1,'user_read'),(25,'Add User','/admin/users/add','fas fa-plus',23,2,1,'user_create'),(26,'Roles & Permissions','/admin/roles','fas fa-shield-alt',23,3,1,'user_manage_roles'),(27,'Content','#','fas fa-file',0,3,1,'content_read'),(28,'Reports','#','fas fa-chart-bar',0,4,1,'view_reports'),(29,'System','#','fas fa-cog',0,5,1,'system_settings'),(30,'Application','#','fas fa-app',0,6,1,'application'),(31,'Configuration','/app/configuration','fas fa-file',30,1,1,'app_conf'),(32,'Dashboard','/app/dashboard','fas fa-dashboard',30,2,1,'app_dash');
/*!40000 ALTER TABLE `menu_items` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `menus`
--

DROP TABLE IF EXISTS `menus`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `menus` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(64) NOT NULL,
  `controller` varchar(64) DEFAULT NULL,
  `parent_id` int DEFAULT NULL,
  `is_show` tinyint(1) DEFAULT NULL,
  `lock` int DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `menus`
--

LOCK TABLES `menus` WRITE;
/*!40000 ALTER TABLE `menus` DISABLE KEYS */;
INSERT INTO `menus` VALUES (1,'Home','',0,1,NULL),(2,'System Administration','sysadmin',0,1,NULL),(3,'Reports','reports',0,1,NULL);
/*!40000 ALTER TABLE `menus` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `permissions`
--

DROP TABLE IF EXISTS `permissions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `permissions` (
  `permission_id` int NOT NULL AUTO_INCREMENT,
  `permission_name` varchar(100) NOT NULL,
  `permission_description` text,
  `category` varchar(50) DEFAULT 'General',
  PRIMARY KEY (`permission_id`),
  UNIQUE KEY `permission_name` (`permission_name`)
) ENGINE=InnoDB AUTO_INCREMENT=16 DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `permissions`
--

LOCK TABLES `permissions` WRITE;
/*!40000 ALTER TABLE `permissions` DISABLE KEYS */;
INSERT INTO `permissions` VALUES (1,'user_create','Create new users','User Management'),(2,'user_read','View users','User Management'),(3,'user_update','Edit users','User Management'),(4,'user_delete','Delete users','User Management'),(5,'user_manage_roles','Manage user roles','User Management'),(6,'content_create','Create content','Content Management'),(7,'content_edit','Edit content','Content Management'),(8,'content_delete','Delete content','Content Management'),(9,'system_settings','Manage system settings','System'),(10,'view_reports','View system reports','Reports'),(11,'manage_users','Can manage users','General'),(12,'application','Application setting','Application'),(13,'app_conf','Application Configuration','Application'),(14,'app_dash','Application Dashboard','Application'),(15,'content_read','View Content','Content Management');
/*!40000 ALTER TABLE `permissions` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `role_permissions`
--

DROP TABLE IF EXISTS `role_permissions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `role_permissions` (
  `role_id` int NOT NULL,
  `permission_id` int NOT NULL,
  `granted_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`role_id`,`permission_id`),
  KEY `permission_id` (`permission_id`),
  CONSTRAINT `role_permissions_ibfk_1` FOREIGN KEY (`role_id`) REFERENCES `roles` (`role_id`) ON DELETE CASCADE,
  CONSTRAINT `role_permissions_ibfk_2` FOREIGN KEY (`permission_id`) REFERENCES `permissions` (`permission_id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `role_permissions`
--

LOCK TABLES `role_permissions` WRITE;
/*!40000 ALTER TABLE `role_permissions` DISABLE KEYS */;
INSERT INTO `role_permissions` VALUES (1,1,'2025-08-22 16:44:27'),(1,2,'2025-08-22 16:44:27'),(1,3,'2025-08-22 16:44:27'),(1,4,'2025-08-22 16:44:27'),(1,5,'2025-08-22 16:44:27'),(1,6,'2025-08-22 16:44:27'),(1,7,'2025-08-22 16:44:27'),(1,8,'2025-08-22 16:44:27'),(1,9,'2025-08-22 16:44:27'),(1,10,'2025-08-22 16:44:27'),(1,11,'2025-09-01 09:58:08'),(1,12,'2025-09-08 10:08:50'),(1,13,'2025-09-11 08:37:50'),(1,14,'2025-09-11 08:37:50'),(1,15,'2025-09-11 09:40:54'),(4,12,'2025-09-12 07:37:20'),(4,13,'2025-09-14 00:53:07'),(4,14,'2025-09-12 07:37:50');
/*!40000 ALTER TABLE `role_permissions` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `roles`
--

DROP TABLE IF EXISTS `roles`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `roles` (
  `role_id` int NOT NULL AUTO_INCREMENT,
  `role_name` varchar(50) NOT NULL,
  `role_description` text,
  `is_active` tinyint(1) DEFAULT '1',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `is_default` tinyint(1) DEFAULT '0',
  PRIMARY KEY (`role_id`),
  UNIQUE KEY `role_name` (`role_name`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `roles`
--

LOCK TABLES `roles` WRITE;
/*!40000 ALTER TABLE `roles` DISABLE KEYS */;
INSERT INTO `roles` VALUES (1,'Super Administrator','Has full access to all system features',1,'2025-08-22 16:43:26',0),(2,'Administrator','Can manage users and content',1,'2025-08-22 16:43:26',0),(3,'Moderator','Can moderate content and manage basic user functions',1,'2025-08-22 16:43:26',0),(4,'User','Regular user with basic access',1,'2025-08-22 16:43:26',1);
/*!40000 ALTER TABLE `roles` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `tUser`
--

DROP TABLE IF EXISTS `tUser`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tUser` (
  `userid` int NOT NULL AUTO_INCREMENT,
  `username` varchar(64) NOT NULL,
  `password_hash` varchar(128) NOT NULL,
  `email` varchar(120) NOT NULL,
  `roleid` int DEFAULT NULL,
  `isLogin` tinyint(1) DEFAULT NULL,
  `first_name` varchar(100) DEFAULT NULL,
  `last_name` varchar(100) DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT '1',
  `last_login` timestamp NULL DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`userid`),
  UNIQUE KEY `username` (`username`),
  UNIQUE KEY `email` (`email`),
  KEY `roleid` (`roleid`),
  CONSTRAINT `tUser_ibfk_1` FOREIGN KEY (`roleid`) REFERENCES `roles` (`role_id`)
) ENGINE=InnoDB AUTO_INCREMENT=16 DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `tUser`
--

LOCK TABLES `tUser` WRITE;
/*!40000 ALTER TABLE `tUser` DISABLE KEYS */;
INSERT INTO `tUser` VALUES (2,'ade','pbkdf2:sha256:600000$AV5wOa0jwSObERno$bd757485001af8227047bf0e706b9356df519d4b293bfe6d8fae7f409bb370a8','ade@yahoo.com',1,0,NULL,NULL,1,'2025-09-20 00:02:04','2025-08-22 16:43:54','2025-09-20 07:02:04'),(3,'superadmin','pbkdf2:sha256:600000$2d8ohHrKtYUkQaBc$e13fa52d4ce31ef60b8536b1749d2eef0505a74959a64c13ef283d782a7223f9','superadmin@raisingstar.com',1,NULL,'Super','Admin',1,NULL,'2025-08-23 13:40:14','2025-08-25 07:27:27'),(5,'admin','pbkdf2:sha256:600000$oOXqjnWLM1Q6Cjts$dc1ad52ec879ad4d96aa8de131eb41bd20408c0a90e43479d33056d4b2344d92','admin@raisingstar.com',1,NULL,'Super','Admin',1,'2025-09-11 01:43:17','2025-08-24 05:44:22','2025-09-11 08:43:16'),(6,'James','pbkdf2:sha256:600000$uh3P9oLKsx4g0Akv$f6dac4aee573199894ac2485001286fe49f0717c885f3bbd87e0c07ea72d9fd3','james@yahoo.com',4,0,'James','Aiha',0,NULL,'2025-08-24 05:49:25','2025-08-25 07:35:39'),(7,'Joko','pbkdf2:sha256:600000$ZkrIoqgvGC8n4eAa$57ba68015bfa603fc3083f4452fec33818d58f44fa1dc2cff6f0507318e2b086','joko@example.com',1,0,NULL,NULL,1,'2025-08-25 00:35:22','2025-08-25 07:35:10','2025-08-25 07:35:21'),(8,'Olga','pbkdf2:sha256:600000$8M80lbjoiat90M5Y$4175cdd55b120d11023bfe7ca4d9b3045e0ce3537ca25bde446e34a814c015a1','olga@sepaturoda.com',2,0,'Olga Sang Sepatu','Roda Queen',0,'2025-08-27 00:10:21','2025-08-25 07:36:14','2025-09-02 09:57:37'),(9,'Anwar','pbkdf2:sha256:600000$vPAGr4BrqGyRb0tf$61007e12b4c7316b974a6a93d665360a781325e36cbf059220fc3748438c4094','anwar@example.com',1,0,'Anwar Sadat','',1,'2025-09-02 01:01:17','2025-08-25 07:41:40','2025-09-02 08:06:02'),(11,'Dojo','pbkdf2:sha256:600000$h5eOh7shSBC7i5WX$2bce45909288a98d3d7a185b5ccd6acbe7105937e2dcf224337b44e7a793b3db','dojo@cat.com',1,0,'Dojo','Cat',0,NULL,'2025-08-25 08:54:33','2025-09-03 08:20:40'),(12,'cek','pbkdf2:sha256:600000$FtouXV544FtofpAf$bfe916bd068af4d748220336453f99bcfb2e417d4eaca0e834c178d8d716cf67','cek@hjsd.com',4,0,'cek','cek',1,'2025-09-04 00:45:13','2025-08-27 07:24:41','2025-09-04 07:45:13'),(13,'saddam','pbkdf2:sha256:600000$OnjIibYa6Zek0IQn$835fbb2c6e100b63b478bcfea7ed8152215dee5e843a2e38a9683874e17cbaa7','saddam@iraq.ir',2,0,'Saddam','Hussein',1,'2025-09-02 02:56:13','2025-09-02 09:55:59','2025-09-03 10:18:51'),(14,'Roni','pbkdf2:sha256:600000$p2upRc6vFDZkyo8X$b6147a1ee670b9406c781899f99a149001e1cbdc2c9c2942af8435c869398fd6','Roni@roni.com',4,0,'Roni','Rona',1,'2025-09-20 00:43:29','2025-09-08 03:51:10','2025-09-20 07:43:29'),(15,'jack','pbkdf2:sha256:600000$2bh9eDh7yh5s3h50$8ea4615410feed7a97c8a52c583a103ff7f30771119ccdd2455a599880e2a0eb','jack@sparrow.co.id',1,0,'Jack','Jack Sparrow',1,'2025-09-11 02:23:58','2025-09-11 09:23:12','2025-09-11 09:23:57');
/*!40000 ALTER TABLE `tUser` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-09-20 15:59:46

-- MySQL dump 10.13  Distrib 8.0.43, for Win64 (x86_64)
--
-- Host: localhost    Database: resume_maker
-- ------------------------------------------------------
-- Server version	8.0.43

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
-- Table structure for table `password_resets`
--

DROP TABLE IF EXISTS `password_resets`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `password_resets` (
  `id` int NOT NULL AUTO_INCREMENT,
  `email` varchar(255) DEFAULT NULL,
  `token` varchar(255) DEFAULT NULL,
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `password_resets`
--

LOCK TABLES `password_resets` WRITE;
/*!40000 ALTER TABLE `password_resets` DISABLE KEYS */;
/*!40000 ALTER TABLE `password_resets` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `resumes`
--

DROP TABLE IF EXISTS `resumes`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `resumes` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `title` varchar(255) NOT NULL,
  `data` json NOT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `resumes_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=33 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `resumes`
--

LOCK TABLES `resumes` WRITE;
/*!40000 ALTER TABLE `resumes` DISABLE KEYS */;
INSERT INTO `resumes` VALUES (5,3,'Ghana Gudela','{\"about\": \"Energetic EEE graduate with a strong foundation in Python, Data Structures, and OOPs, seeking an entry-level Software Developer position to apply programming and analytical skills in developing efficient, technology-driven\\r\\n solutions.\", \"email\": \"ghana19183@gmail.com\", \"phone\": \"+919492223244\", \"photo\": \"/static/uploads\\\\f49d2388-6065-4665-b300-bf7c6ab35d6b.png\", \"title\": \"Python Full Stack Developer\", \"linked\": \"www.linkedin.com/in/ghana-shyam-gudela-151a23295\", \"skills\": [\"\", \"Python • Advanced\", \"MYSQL • Advanced\", \"HTML • Advanced\", \"CSS • Advanced\", \"Bootstrap • Advanced\", \"Flask • Advanced\", \"Power BI • Advanced\", \"Excel • Advanced\"], \"lastName\": \"Gudela\", \"projects\": [\" Arudino Driven Underground Cable Fault Detection using IOT\", \" Pizza Sales Analytics Project\", \" Weather Forecast Application\"], \"template\": \"desgin1\", \"firstName\": \"Ghana\", \"experience\": \"0-1\", \"internships\": [\" Talent Shine India Pvt. Ltd.– Cloud Services , Remote  June 14– July 29, 2024  • Learned about deploying and managing cloud-based applications in a simulated environment. .  • Gained hands-on experience with fundamental cloud concepts including IaaS, PaaS, and SaaS models.\", \" Pantech eLearning– Python Developer Intern , Remote  May 12– June 12, 2023  • Learned and applied core Python concepts including data structures, object-oriented programming, and file  handling.  • Developed and tested Python programs to solve real-world problems as part of guided assignments and projects\"], \"certificates\": [\" Python Essentials 1– Cisco Networking Academy\", \"Fundamentals of Artficial Intelligence– IBM Skillhub\", \" Data Analytics Job Simulation using Tableau– Forage\"]}','2025-11-15 06:09:39'),(6,3,'Ghana Gudela','{\"about\": \"ssdsadfasdfajfsdjfdjfdjsddsijfdsijds\", \"email\": \"ghana19183@gmail.com\", \"phone\": \"+919492223244\", \"photo\": \"/static/uploads\\\\f79058a4-7267-46e6-9c50-91a7a718430d.jpg\", \"title\": \"sql developer\", \"linked\": \"fgsdgffdgg\", \"skills\": [\"sad • Intermediate\", \"sdf • Intermediate\", \"sdvsdvsadasd • Expert\", \"sdfasdfasdf • Beginner\"], \"lastName\": \"Gudela\", \"projects\": [\"adfasdfsdf\", \"sdsdfsdf\"], \"template\": \"desgin3\", \"education\": [], \"firstName\": \"Ghana\", \"experience\": \"0-1\", \"internships\": [\"sdfasdfasdfsdf\", \"sdfsasdf\"], \"certificates\": [\"xcvxcv\", \"sdfsfsgsad\"]}','2025-11-15 06:24:07'),(7,3,'Ghana Gudela','{\"about\": \"adfAFfFFSF\", \"email\": \"ghana19183@gmail.com\", \"phone\": \"+919492223244\", \"photo\": \"/static/uploads\\\\5a32677b-b0e8-40f3-abc3-ce71eaeec35c.jpg\", \"title\": \"\", \"linked\": \"fgsdgffdgg\", \"skills\": [\"pyhton • Intermediate\", \"sql • Beginner\", \"html • Expert\"], \"lastName\": \"Gudela\", \"projects\": [\" Weather Forecast Application\", \" Pizza Sales Analytics Project\", \" Arudino Driven Underground Cable Fault Detection using IOT\"], \"template\": \"design4\", \"education\": [\"SIR C.R.Reddy college of engineering-(Apr 2025)-Eluru,Andhra Pradesh\"], \"firstName\": \"Ghana\", \"experience\": \"0-1\", \"internships\": [\" Pantech eLearning– Python Developer Intern , Remote  May 12– June 12, 2023  • Learned and applied core Python concepts including data structures, object-oriented programming, and file  handling.  • Developed and tested Python programs to solve real-world problems as part of guided assignments and projects\", \"Talent Shine India Pvt. Ltd.– Cloud Services , Remote  June 14– July 29, 2024  • Learned about deploying and managing cloud-based applications in a simulated environment. .  • Gained hands-on experience with fundamental cloud concepts including IaaS, PaaS, and SaaS models\"], \"certificates\": [\" Data Analytics Job Simulation using Tableau– Forage\", \" Python Essentials 1– Cisco Networking Academy\", \" Fundamentals of Artficial Intelligence– IBM Skillhub\"]}','2025-11-15 06:27:39'),(8,14,'Ghana Gudela','{\"about\": \"Seeking for fdghjkjl;lfghjkl;l\", \"email\": \"ghana19183@gmail.com\", \"phone\": \"+919492223244\", \"photo\": \"/static/uploads\\\\f31c0eea-de65-4518-8c8e-7b76743a3c0f.png\", \"title\": \"Python  Full Stack Developer\", \"linked\": \"www.linkedin.com/in/ghana-shyam-gudela-151a23295\", \"skills\": [\"flask • Advanced\", \"html • Advanced\"], \"lastName\": \"Gudela\", \"projects\": [\" Weather Forecast Application\", \"ddfgghjkjjhhgfd\"], \"template\": \"desgin1\", \"education\": [\"SIR C.R.Reddy college of engineering-(Apr 2025)-Eluru,Andhra Pradesh\"], \"firstName\": \"Ghana\", \"experience\": \"0-1\", \"internships\": [\" Pantech eLearning– Python Developer Intern , Remote  May 12– June 12, 2023  • Learned and applied core Python concepts including data structures, object-oriented programming, and file  handling.  • Developed and tested Python programs to solve real-world problems as part of guided assignments and projects\", \"zdvfsa\"], \"certificates\": [\" Data Analytics Job Simulation using Tableau– Forage\", \"sdsadfsadf\"]}','2025-11-15 08:45:51'),(11,17,' ','{\"about\": \"\", \"email\": \"\", \"phone\": \"\", \"title\": \"\", \"linked\": \"\", \"skills\": [], \"lastName\": \"\", \"projects\": [], \"template\": \"desgin1\", \"education\": [], \"firstName\": \"\", \"experience\": \"0-1\", \"internships\": [], \"certificates\": []}','2026-01-01 19:21:06'),(12,17,' ','{\"about\": \"\", \"email\": \"\", \"phone\": \"\", \"title\": \"\", \"linked\": \"\", \"skills\": [], \"lastName\": \"\", \"projects\": [], \"template\": \"desgin1\", \"education\": [], \"firstName\": \"\", \"experience\": \"0-1\", \"internships\": [], \"certificates\": []}','2026-01-01 19:28:31'),(13,17,' ','{\"about\": \"\", \"email\": \"\", \"phone\": \"\", \"title\": \"\", \"linked\": \"\", \"skills\": [], \"lastName\": \"\", \"projects\": [{\"title\": \"dfsdf\", \"end_date\": \"Mar 2027\"}], \"template\": \"design4\", \"education\": [], \"firstName\": \"\", \"experience\": \"0-1\", \"internships\": [], \"certificates\": []}','2026-01-01 19:29:06'),(14,3,' ','{\"about\": \"\", \"email\": \"\", \"phone\": \"\", \"title\": \"\", \"linked\": \"\", \"skills\": [], \"lastName\": \"\", \"projects\": [], \"template\": \"desgin1\", \"education\": [], \"firstName\": \"\", \"experience\": \"0-1\", \"internships\": [], \"certificates\": []}','2026-01-02 05:15:47'),(15,3,' ','{\"about\": \"\", \"email\": \"\", \"phone\": \"\", \"title\": \"\", \"linked\": \"\", \"skills\": [], \"lastName\": \"\", \"projects\": [], \"template\": \"desgin1\", \"education\": [], \"firstName\": \"\", \"experience\": \"0-1\", \"internships\": [], \"certificates\": []}','2026-01-02 05:18:31'),(16,3,' ','{\"about\": \"\", \"email\": \"\", \"phone\": \"\", \"title\": \"\", \"linked\": \"\", \"skills\": [], \"lastName\": \"\", \"projects\": [], \"template\": \"desgin1\", \"education\": [], \"firstName\": \"\", \"experience\": \"0-1\", \"internships\": [], \"certificates\": []}','2026-01-02 05:30:55'),(17,3,' ','{\"about\": \"\", \"email\": \"\", \"phone\": \"\", \"title\": \"\", \"linked\": \"\", \"skills\": [], \"lastName\": \"\", \"projects\": [], \"template\": \"desgin1\", \"education\": [], \"firstName\": \"\", \"experience\": \"0-1\", \"internships\": [], \"certificates\": []}','2026-01-02 05:34:01'),(18,3,' ','{\"about\": \"\", \"email\": \"\", \"phone\": \"\", \"title\": \"\", \"linked\": \"\", \"skills\": [], \"lastName\": \"\", \"projects\": [], \"template\": \"desgin1\", \"education\": [], \"firstName\": \"\", \"experience\": \"0-1\", \"internships\": [], \"certificates\": []}','2026-01-02 05:34:20'),(19,3,' ','{\"about\": \"\", \"email\": \"\", \"phone\": \"\", \"title\": \"\", \"linked\": \"p\';k\", \"skills\": [], \"lastName\": \"\", \"projects\": [], \"template\": \"desgin3\", \"education\": [], \"firstName\": \"\", \"experience\": \"0-1\", \"internships\": [], \"certificates\": []}','2026-01-02 05:34:59'),(20,3,' ','{\"about\": \"\", \"email\": \"\", \"phone\": \"\", \"title\": \"\", \"linked\": \"kh\", \"skills\": [], \"lastName\": \"\", \"projects\": [], \"template\": \"desgin1\", \"education\": [], \"firstName\": \"\", \"experience\": \"0-1\", \"internships\": [], \"certificates\": []}','2026-01-02 05:38:32'),(21,3,' ','{\"about\": \"\", \"email\": \"\", \"phone\": \"\", \"title\": \"\", \"linked\": \"dfsdf\", \"skills\": [], \"lastName\": \"\", \"projects\": [], \"template\": \"desgin1\", \"education\": [], \"firstName\": \"\", \"experience\": \"0-1\", \"internships\": [], \"certificates\": []}','2026-01-02 05:52:59'),(22,3,' ','{\"about\": \"\", \"email\": \"\", \"links\": [{\"url\": \"fsj\", \"label\": \"tsj\"}], \"phone\": \"\", \"title\": \"\", \"github\": \"sth\", \"linked\": \"sedry\", \"skills\": [], \"lastName\": \"\", \"projects\": [], \"template\": \"desgin1\", \"education\": [], \"firstName\": \"\", \"experience\": \"0-1\", \"experiences\": [], \"internships\": [], \"certificates\": []}','2026-01-02 05:55:31'),(23,3,' ','{\"about\": \"\", \"email\": \"\", \"links\": [{\"url\": \"kgu\", \"label\": \"h\"}], \"phone\": \"\", \"title\": \"\", \"github\": \"jh\", \"linked\": \"jb\", \"skills\": [], \"lastName\": \"\", \"location\": \"vijg\", \"projects\": [], \"template\": \"desgin1\", \"education\": [], \"firstName\": \"\", \"experience\": \"0-1\", \"experiences\": [], \"internships\": [], \"certificates\": []}','2026-01-02 10:06:07'),(24,3,' ','{\"about\": \"\", \"email\": \"\", \"links\": [{\"url\": \"sdgf\", \"label\": \"sdfg\"}], \"phone\": \"\", \"title\": \"\", \"github\": \"dfg\", \"linked\": \"dsgs\", \"skills\": [], \"lastName\": \"\", \"location\": \"dfg\", \"projects\": [], \"template\": \"desgin1\", \"education\": [], \"firstName\": \"\", \"experience\": \"0-1\", \"experiences\": [], \"internships\": [], \"certificates\": []}','2026-01-02 10:14:33'),(25,3,' ','{\"about\": \"\", \"email\": \"\", \"links\": [], \"phone\": \"\", \"title\": \"\", \"github\": \"\", \"linked\": \"\", \"skills\": [], \"lastName\": \"\", \"location\": \"drya\", \"projects\": [], \"template\": \"desgin1\", \"education\": [], \"firstName\": \"\", \"experience\": \"0-1\", \"experiences\": [], \"internships\": [], \"certificates\": []}','2026-01-02 10:28:12'),(26,3,' ','{\"about\": \"\", \"email\": \"\", \"links\": [{\"url\": \"d\", \"label\": \"ds\"}], \"phone\": \"\", \"title\": \"\", \"github\": \"dfgh\", \"linked\": \"dfh\", \"skills\": [], \"lastName\": \"\", \"location\": \"kkkkkkkkklh\", \"projects\": [], \"template\": \"desgin1\", \"education\": [], \"firstName\": \"\", \"experience\": \"0-1\", \"experiences\": [], \"internships\": [], \"certificates\": []}','2026-01-02 10:34:59'),(27,3,' ','{\"about\": \"\", \"email\": \"\", \"links\": [], \"phone\": \"\", \"title\": \"\", \"github\": \"\", \"linked\": \"\", \"skills\": [], \"lastName\": \"\", \"location\": \"\", \"projects\": [], \"template\": \"desgin1\", \"education\": [], \"firstName\": \"\", \"experience\": \"1-3\", \"experiences\": [], \"internships\": [], \"certificates\": []}','2026-01-02 10:40:37'),(28,3,' ','{\"about\": \"\", \"email\": \"\", \"links\": [], \"phone\": \"\", \"title\": \"\", \"github\": \"\", \"linked\": \"\", \"skills\": [], \"lastName\": \"\", \"location\": \"\", \"projects\": [], \"template\": \"desgin3\", \"education\": [], \"firstName\": \"\", \"experience\": \"0-1\", \"experiences\": [], \"internships\": [], \"certificates\": []}','2026-01-02 10:50:53'),(29,3,' ','{\"about\": \"\", \"email\": \"\", \"links\": [], \"phone\": \"\", \"title\": \"\", \"github\": \"\", \"linked\": \"\", \"skills\": [], \"lastName\": \"\", \"location\": \"fgsg\", \"projects\": [], \"template\": \"desgin1\", \"education\": [], \"firstName\": \"\", \"experience\": \"0-1\", \"experiences\": [], \"internships\": [], \"certificates\": []}','2026-01-02 10:57:56'),(30,3,' ','{\"about\": \"\", \"email\": \"\", \"links\": [], \"phone\": \"\", \"title\": \"\", \"github\": \"\", \"linked\": \"ef\", \"skills\": [], \"lastName\": \"\", \"location\": \"dfdgs\", \"projects\": [], \"template\": \"desgin1\", \"education\": [], \"firstName\": \"\", \"experience\": \"0-1\", \"experiences\": [], \"internships\": [], \"certificates\": []}','2026-01-02 10:58:19'),(31,3,' ','{\"about\": \"\", \"email\": \"\", \"links\": [], \"phone\": \"\", \"title\": \"\", \"github\": \"sdf\", \"linked\": \"dfg\", \"skills\": [], \"lastName\": \"\", \"location\": \"fg\", \"projects\": [], \"template\": \"desgin1\", \"education\": [], \"firstName\": \"\", \"experience\": \"0-1\", \"experiences\": [], \"internships\": [], \"certificates\": []}','2026-01-02 11:00:47'),(32,3,' ','{\"about\": \"\", \"email\": \"\", \"links\": [], \"phone\": \"\", \"title\": \"\", \"github\": \"\", \"linked\": \"\", \"skills\": [], \"lastName\": \"\", \"location\": \"zsd\", \"projects\": [], \"template\": \"design4\", \"education\": [], \"firstName\": \"\", \"experience\": \"0-1\", \"experiences\": [], \"internships\": [], \"certificates\": []}','2026-01-02 11:09:31');
/*!40000 ALTER TABLE `resumes` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(100) DEFAULT NULL,
  `email` varchar(150) DEFAULT NULL,
  `password` varchar(255) DEFAULT NULL,
  `totp_secret` varchar(128) DEFAULT NULL,
  `last_login` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `email` (`email`)
) ENGINE=InnoDB AUTO_INCREMENT=18 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (1,'Ghana Shyam Gudela','ghana19183@gmail.com','Ghana@1230',NULL,'2026-01-02 23:07:25'),(3,'Ghana Shyam Gudela','ghanagudela@gmail.com','Ghana@1230',NULL,'2026-01-02 22:21:03'),(7,'Ghana Shyam Gudela','ghanaghana@gmail.com','Ghana@1230',NULL,NULL),(14,'Ghana ','ghanag@gmail.com','Ghana@1230',NULL,NULL),(15,'Ghana Shyam Gudela','ghana.btechmails@gmail.com','Ghana@1230',NULL,NULL),(17,'Ghana Shyam Gudela','karanchowdary07@gmail.com','Ghana@1230','4YCOK6JR5CSNSOILMWYU2YO35VG4A32A',NULL);
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-01-02 23:49:10

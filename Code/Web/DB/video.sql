-- phpMyAdmin SQL Dump
-- version 5.1.1
-- https://www.phpmyadmin.net/
--
-- 主機： 127.0.0.1
-- 產生時間： 2022-01-02 17:29:58
-- 伺服器版本： 10.4.21-MariaDB
-- PHP 版本： 8.0.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- 資料庫: `video`
--
CREATE DATABASE IF NOT EXISTS `video` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
USE `video`;

-- --------------------------------------------------------

--
-- 資料表結構 `data`
--

CREATE TABLE `data` (
  `id` int(10) NOT NULL,
  `year` varchar(15) COLLATE utf8_unicode_ci DEFAULT NULL,
  `month` varchar(15) COLLATE utf8_unicode_ci NOT NULL,
  `date` varchar(15) COLLATE utf8_unicode_ci NOT NULL,
  `time` varchar(10) COLLATE utf8_unicode_ci DEFAULT NULL,
  `Event_category` varchar(50) COLLATE utf8_unicode_ci DEFAULT NULL,
  `Position` varchar(50) COLLATE utf8_unicode_ci DEFAULT NULL,
  `Camera_name` varchar(50) COLLATE utf8_unicode_ci DEFAULT NULL,
  `Filename` varchar(60) COLLATE utf8_unicode_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;

--
-- 傾印資料表的資料 `data`
--

INSERT INTO `data` (`id`, `year`, `month`, `date`, `time`, `Event_category`, `Position`, `Camera_name`, `Filename`) VALUES
(1, '2001', '01', '01', '1200', 'Fight', '世新大學正門口', 'ShihHsinUniversity', '1_20010101_1200_Fight_世新大學正門口_ShihHsinUniversity'),
(2, '2000', '02', '02', '1300', 'Abnormal ', '世新大學側門', 'ShihHsinUniversity', '2_20000202_1300_Abnormal _世新大學側門_ShihHsinUniversity'),
(3, '2000', '01', '05', '1410', 'DangerousItem', '世新大學側門', 'ShihHsinUniversity', '3_20000105_1410_DangerousGoods_世新大學側門_ShihHsinUniversity'),
(4, '1999', '12', '20', '1520', 'Fight', '景美夜市', 'Jingmei', '4_19991220_1520_Fight_景美夜市_Jingmei'),
(5, '2000', '05', '05', '1500', 'DangerousItem', '景美夜市', 'Jingmei', '5_20000505_1500_DangerousGoods_景美夜市_Jingmei'),
(6, '2000', '02', '08', '1200', 'Fight', '世新大學側門', 'ShihHsinUniversity', '6_20000208_1200_Fight_世新大學側門_ShihHsinUniversity'),
(7, '2000', '07', '08', '1300', 'Fight', '世新大學正門口', 'ShihHsinUniversity', '7_20000708_1300_Fight_世新大學正門口_ShihHsinUniversity'),
(8, '2000', '08', '15', '1200', 'Fight', '景美夜市', 'Jingmei', '8_20000815_1200_Fight_景美夜市_Jingmei'),
(9, '2000', '09', '27', '1500', 'Fight', '世新大學側門', 'ShihHsinUniversity', '9_20000927_1500_Fight_世新大學側門_ShihHsinUniversity');

-- --------------------------------------------------------

--
-- 資料表結構 `logindata`
--

CREATE TABLE `logindata` (
  `Name` varchar(20) COLLATE utf8_unicode_ci NOT NULL,
  `Account` varchar(30) COLLATE utf8_unicode_ci NOT NULL,
  `Password` varchar(30) COLLATE utf8_unicode_ci NOT NULL,
  `Phone` varchar(15) COLLATE utf8_unicode_ci NOT NULL,
  `Email` varchar(50) COLLATE utf8_unicode_ci NOT NULL,
  `Unit` varchar(30) COLLATE utf8_unicode_ci NOT NULL,
  `Lineid` varchar(30) COLLATE utf8_unicode_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_unicode_ci;

--
-- 已傾印資料表的索引
--

--
-- 資料表索引 `data`
--
ALTER TABLE `data`
  ADD PRIMARY KEY (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;

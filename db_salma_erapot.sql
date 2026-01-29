-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Jan 28, 2026 at 05:08 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `db_salma_erapot`
--

-- --------------------------------------------------------

--
-- Table structure for table `tbsalma_absensi`
--

CREATE TABLE `tbsalma_absensi` (
  `salma_id_absensi` int(11) NOT NULL,
  `salma_nis` int(11) NOT NULL,
  `salma_sakit` int(11) NOT NULL,
  `salma_izin` int(11) NOT NULL,
  `salma_alfa` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbsalma_absensi`
--

INSERT INTO `tbsalma_absensi` (`salma_id_absensi`, `salma_nis`, `salma_sakit`, `salma_izin`, `salma_alfa`) VALUES
(1, 11111, 0, 6, 0),
(2, 4444, 2, 0, 0),
(3, 22222, 4, 1, 0),
(4, 33333, 0, 5, 1);

-- --------------------------------------------------------

--
-- Table structure for table `tbsalma_guru`
--

CREATE TABLE `tbsalma_guru` (
  `salma_id_guru` int(11) NOT NULL,
  `salma_nip` varchar(30) NOT NULL,
  `salma_nama` varchar(100) NOT NULL,
  `salma_mapel_utama` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbsalma_guru`
--

INSERT INTO `tbsalma_guru` (`salma_id_guru`, `salma_nip`, `salma_nama`, `salma_mapel_utama`) VALUES
(1, '12345678954256', 'Diana', 'Matematika'),
(2, '1542369874613', 'Florina', 'Sejarah'),
(3, '1245698745215', 'Danu', 'Bahasa Indonesia'),
(4, '12456887955', 'Diana', 'Bahasa Inggris');

-- --------------------------------------------------------

--
-- Table structure for table `tbsalma_kelas`
--

CREATE TABLE `tbsalma_kelas` (
  `salma_id_kelas` int(11) NOT NULL,
  `salma_nama_kelas` varchar(20) NOT NULL,
  `salma_tingkat` enum('X','XI','XII') NOT NULL,
  `salma_id_guru` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbsalma_kelas`
--

INSERT INTO `tbsalma_kelas` (`salma_id_kelas`, `salma_nama_kelas`, `salma_tingkat`, `salma_id_guru`) VALUES
(1, 'XI RPL B', 'XI', 1),
(2, 'X RPL B', 'X', 2),
(3, 'X RPL A', 'X', 3),
(4, 'XII RPL B', 'XII', 4),
(5, 'XI RPL A', 'XI', 2),
(6, 'XII RPL A', 'XII', 3);

-- --------------------------------------------------------

--
-- Table structure for table `tbsalma_mapel`
--

CREATE TABLE `tbsalma_mapel` (
  `salma_id_mapel` int(11) NOT NULL,
  `salma_nama_mapel` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbsalma_mapel`
--

INSERT INTO `tbsalma_mapel` (`salma_id_mapel`, `salma_nama_mapel`) VALUES
(1, 'Matematika'),
(2, 'Sejarah'),
(3, 'Bahasa Indonesia'),
(4, 'Bahasa Inggris'),
(5, 'Bahasa Jepang'),
(6, 'Bahasa Sunda'),
(7, 'PAI Budi Pekerti'),
(8, 'PJOK'),
(9, 'Seni Budaya'),
(10, 'Dasar PPLG'),
(11, 'Kewirausahaan');

-- --------------------------------------------------------

--
-- Table structure for table `tbsalma_nilai`
--

CREATE TABLE `tbsalma_nilai` (
  `salma_id_nilai` varchar(10) NOT NULL,
  `salma_nis` int(11) NOT NULL,
  `salma_id_mapel` int(11) NOT NULL,
  `salma_nilai_pengetahuan` int(11) NOT NULL,
  `salma_nilai_keterampilan` int(11) NOT NULL,
  `salma_tahun_ajaran` varchar(11) NOT NULL,
  `salma_predikat` char(2) NOT NULL,
  `salma_keterangan` text NOT NULL,
  `salma_semester` enum('Ganjil','Genap') NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbsalma_nilai`
--

INSERT INTO `tbsalma_nilai` (`salma_id_nilai`, `salma_nis`, `salma_id_mapel`, `salma_nilai_pengetahuan`, `salma_nilai_keterampilan`, `salma_tahun_ajaran`, `salma_predikat`, `salma_keterangan`, `salma_semester`) VALUES
('NP001', 11111, 3, 98, 99, '2025-2026', 'A', 'Sangat Baik', 'Genap'),
('NP002', 22222, 1, 97, 98, '2025-2026', 'A', 'Sangat Baik', 'Ganjil'),
('NP003', 11111, 5, 87, 88, '2025-2026', 'B', 'Baik', 'Ganjil');

-- --------------------------------------------------------

--
-- Table structure for table `tbsalma_siswa`
--

CREATE TABLE `tbsalma_siswa` (
  `salma_nis` int(11) NOT NULL,
  `salma_nama` varchar(20) NOT NULL,
  `salma_tempat_lahir` varchar(50) NOT NULL,
  `salma_tanggal_lahir` date NOT NULL,
  `salma_alamat` text NOT NULL,
  `salma_jenis_kelamin` enum('Laki-Laki','Perempuan') NOT NULL,
  `salma_id_kelas` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbsalma_siswa`
--

INSERT INTO `tbsalma_siswa` (`salma_nis`, `salma_nama`, `salma_tempat_lahir`, `salma_tanggal_lahir`, `salma_alamat`, `salma_jenis_kelamin`, `salma_id_kelas`) VALUES
(4444, 'Kasih', 'Cimahi', '2021-01-21', 'Sukarasa', 'Perempuan', 4),
(11111, 'Banu', 'Bandung', '2026-01-20', 'Cipageran', 'Laki-Laki', 2),
(22222, 'Riana', 'Cimahi', '2021-01-08', 'Citeureup', 'Perempuan', 3),
(33333, 'Ridhan', 'Jakarta', '2026-01-15', 'Padalarang', 'Laki-Laki', 1),
(123456, 'Aruby', 'Cimahi', '2019-01-16', 'Citeureup', 'Perempuan', 4);

-- --------------------------------------------------------

--
-- Table structure for table `tbsalma_user`
--

CREATE TABLE `tbsalma_user` (
  `salma_id_user` int(11) NOT NULL,
  `salma_nama` varchar(100) NOT NULL,
  `salma_username` varchar(50) NOT NULL,
  `salma_password` varchar(100) NOT NULL,
  `salma_role` enum('admin','guru','wali kelas') NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tbsalma_user`
--

INSERT INTO `tbsalma_user` (`salma_id_user`, `salma_nama`, `salma_username`, `salma_password`, `salma_role`) VALUES
(1, 'Diana', 'dianxxx', '123456', 'wali kelas'),
(2, 'Florina', 'floyingxty', '123456', 'guru'),
(3, 'Danu', 'Danuarrzky', '123456', 'admin'),
(4, 'Rasyid', 'rydsaknba', '123456', 'wali kelas');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `tbsalma_absensi`
--
ALTER TABLE `tbsalma_absensi`
  ADD PRIMARY KEY (`salma_id_absensi`),
  ADD KEY `salma_nis` (`salma_nis`);

--
-- Indexes for table `tbsalma_guru`
--
ALTER TABLE `tbsalma_guru`
  ADD PRIMARY KEY (`salma_id_guru`);

--
-- Indexes for table `tbsalma_kelas`
--
ALTER TABLE `tbsalma_kelas`
  ADD PRIMARY KEY (`salma_id_kelas`),
  ADD KEY `4` (`salma_id_guru`);

--
-- Indexes for table `tbsalma_mapel`
--
ALTER TABLE `tbsalma_mapel`
  ADD PRIMARY KEY (`salma_id_mapel`);

--
-- Indexes for table `tbsalma_nilai`
--
ALTER TABLE `tbsalma_nilai`
  ADD PRIMARY KEY (`salma_id_nilai`),
  ADD KEY `2` (`salma_nis`),
  ADD KEY `3` (`salma_id_mapel`);

--
-- Indexes for table `tbsalma_siswa`
--
ALTER TABLE `tbsalma_siswa`
  ADD PRIMARY KEY (`salma_nis`),
  ADD KEY `1` (`salma_id_kelas`);

--
-- Indexes for table `tbsalma_user`
--
ALTER TABLE `tbsalma_user`
  ADD PRIMARY KEY (`salma_id_user`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `tbsalma_absensi`
--
ALTER TABLE `tbsalma_absensi`
  MODIFY `salma_id_absensi` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `tbsalma_guru`
--
ALTER TABLE `tbsalma_guru`
  MODIFY `salma_id_guru` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `tbsalma_kelas`
--
ALTER TABLE `tbsalma_kelas`
  MODIFY `salma_id_kelas` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `tbsalma_mapel`
--
ALTER TABLE `tbsalma_mapel`
  MODIFY `salma_id_mapel` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=12;

--
-- AUTO_INCREMENT for table `tbsalma_user`
--
ALTER TABLE `tbsalma_user`
  MODIFY `salma_id_user` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `tbsalma_absensi`
--
ALTER TABLE `tbsalma_absensi`
  ADD CONSTRAINT `tbsalma_absensi_ibfk_1` FOREIGN KEY (`salma_nis`) REFERENCES `tbsalma_siswa` (`salma_nis`);

--
-- Constraints for table `tbsalma_kelas`
--
ALTER TABLE `tbsalma_kelas`
  ADD CONSTRAINT `4` FOREIGN KEY (`salma_id_guru`) REFERENCES `tbsalma_guru` (`salma_id_guru`);

--
-- Constraints for table `tbsalma_nilai`
--
ALTER TABLE `tbsalma_nilai`
  ADD CONSTRAINT `2` FOREIGN KEY (`salma_nis`) REFERENCES `tbsalma_siswa` (`salma_nis`),
  ADD CONSTRAINT `3` FOREIGN KEY (`salma_id_mapel`) REFERENCES `tbsalma_mapel` (`salma_id_mapel`);

--
-- Constraints for table `tbsalma_siswa`
--
ALTER TABLE `tbsalma_siswa`
  ADD CONSTRAINT `1` FOREIGN KEY (`salma_id_kelas`) REFERENCES `tbsalma_kelas` (`salma_id_kelas`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;

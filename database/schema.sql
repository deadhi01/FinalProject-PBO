
CREATE DATABASE IF NOT EXISTS final_project_pbo;
USE final_project_pbo;

-- 1. Tabel users
CREATE TABLE users (
    id_user INT AUTO_INCREMENT PRIMARY KEY,
    nama VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    role ENUM('admin', 'panitia', 'peserta') NOT NULL
);

-- 2. Tabel events
CREATE TABLE events (
    id_event INT AUTO_INCREMENT PRIMARY KEY,
    nama_event VARCHAR(150) NOT NULL,
    deskripsi TEXT,
    lokasi VARCHAR(150) NOT NULL,
    tanggal DATE NOT NULL,
    kuota INT NOT NULL,
    id_panitia INT NOT NULL,
    FOREIGN KEY (id_panitia) REFERENCES users(id_user)
);

-- 3. Tabel narasumber
CREATE TABLE narasumber (
    id_narasumber INT AUTO_INCREMENT PRIMARY KEY,
    nama VARCHAR(100) NOT NULL,
    keahlian VARCHAR(150),
    email VARCHAR(100),
    no_telepon VARCHAR(20)
);

-- 4. Tabel event_narasumber
CREATE TABLE event_narasumber (
    id_event INT NOT NULL,
    id_narasumber INT NOT NULL,
    PRIMARY KEY (id_event, id_narasumber),
    FOREIGN KEY (id_event)
        REFERENCES events(id_event)
        ON DELETE CASCADE,
    FOREIGN KEY (id_narasumber)
        REFERENCES narasumber(id_narasumber)
        ON DELETE CASCADE
);

-- 5. Tabel registrasi
CREATE TABLE registrasi (
    id_registrasi INT AUTO_INCREMENT PRIMARY KEY,
    id_user INT NOT NULL,
    id_event INT NOT NULL,
    tanggal_registrasi DATETIME DEFAULT CURRENT_TIMESTAMP,
    status ENUM('terdaftar', 'dibatalkan') DEFAULT 'terdaftar',
    UNIQUE (id_user, id_event),
    FOREIGN KEY (id_user) REFERENCES users(id_user),
    FOREIGN KEY (id_event) REFERENCES events(id_event)
);

-- 6. Tabel kehadiran
CREATE TABLE kehadiran (
    id_kehadiran INT AUTO_INCREMENT PRIMARY KEY,
    id_registrasi INT NOT NULL UNIQUE,
    status ENUM('hadir', 'tidak hadir') DEFAULT 'tidak hadir',
    waktu_checkin DATETIME NULL,
    FOREIGN KEY (id_registrasi)
        REFERENCES registrasi(id_registrasi)
);

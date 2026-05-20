SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0;
SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0;
SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION';

-- -----------------------------------------------------
-- Schema mydb
-- -----------------------------------------------------
-- -----------------------------------------------------
-- Schema Client_cards
-- -----------------------------------------------------

-- -----------------------------------------------------
-- Schema Client_cards
-- -----------------------------------------------------
CREATE SCHEMA IF NOT EXISTS `Client_cards` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci ;
USE `Client_cards` ;

-- -----------------------------------------------------
-- Table `Client_cards`.`planned`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `Client_cards`.`planned` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `date_start` DATETIME NOT NULL,
  `date_end` TIME NOT NULL,
  `name` VARCHAR(100) NOT NULL,
  `phone` VARCHAR(45) NOT NULL,
  PRIMARY KEY (`id`))
ENGINE = InnoDB
AUTO_INCREMENT = 16
DEFAULT CHARACTER SET = utf8mb4
COLLATE = utf8mb4_unicode_ci;


-- -----------------------------------------------------
-- Table `Client_cards`.`services`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `Client_cards`.`services` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `name` VARCHAR(100) NOT NULL,
  `price` FLOAT NOT NULL,
  `time` INT NOT NULL,
  `guarantee` BIT(1) NOT NULL DEFAULT b'0',
  PRIMARY KEY (`id`))
ENGINE = InnoDB
AUTO_INCREMENT = 38
DEFAULT CHARACTER SET = utf8mb4
COLLATE = utf8mb4_unicode_ci;


-- -----------------------------------------------------
-- Table `Client_cards`.`appointment_planned`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `Client_cards`.`appointment_planned` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `planned_id` INT NOT NULL,
  `service_id` INT NOT NULL,
  `teeth_numbers` VARCHAR(45) NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  INDEX `fk_appointment_planned_1_idx` (`planned_id` ASC) VISIBLE,
  INDEX `fk_appointment_planned_2_idx` (`service_id` ASC) VISIBLE,
  CONSTRAINT `fk_appointment_planned_1`
    FOREIGN KEY (`planned_id`)
    REFERENCES `Client_cards`.`planned` (`id`)
    ON DELETE CASCADE
    ON UPDATE CASCADE,
  CONSTRAINT `fk_appointment_planned_2`
    FOREIGN KEY (`service_id`)
    REFERENCES `Client_cards`.`services` (`id`)
    ON DELETE CASCADE
    ON UPDATE CASCADE)
ENGINE = InnoDB
AUTO_INCREMENT = 18
DEFAULT CHARACTER SET = utf8mb4
COLLATE = utf8mb4_unicode_ci;


-- -----------------------------------------------------
-- Table `Client_cards`.`patients`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `Client_cards`.`patients` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `name` VARCHAR(100) NOT NULL,
  `phone` VARCHAR(20) NOT NULL,
  PRIMARY KEY (`id`))
ENGINE = InnoDB
AUTO_INCREMENT = 23
DEFAULT CHARACTER SET = utf8mb4
COLLATE = utf8mb4_unicode_ci;


-- -----------------------------------------------------
-- Table `Client_cards`.`doctors`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `Client_cards`.`doctors` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `name` VARCHAR(100) NOT NULL,
  `phone` VARCHAR(20) NOT NULL,
  PRIMARY KEY (`id`))
ENGINE = InnoDB
AUTO_INCREMENT = 4
DEFAULT CHARACTER SET = utf8mb4
COLLATE = utf8mb4_unicode_ci;


-- -----------------------------------------------------
-- Table `Client_cards`.`appointments`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `Client_cards`.`appointments` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `patient_id` INT NOT NULL,
  `doctors_id` INT NOT NULL,
  `date` DATETIME NOT NULL,
  `price` FLOAT NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  INDEX `patient_id` (`patient_id` ASC) VISIBLE,
  INDEX `doctors_id` (`doctors_id` ASC) VISIBLE,
  CONSTRAINT `appointments_ibfk_1`
    FOREIGN KEY (`patient_id`)
    REFERENCES `Client_cards`.`patients` (`id`)
    ON DELETE CASCADE
    ON UPDATE CASCADE,
  CONSTRAINT `appointments_ibfk_2`
    FOREIGN KEY (`doctors_id`)
    REFERENCES `Client_cards`.`doctors` (`id`)
    ON DELETE CASCADE
    ON UPDATE CASCADE)
ENGINE = InnoDB
AUTO_INCREMENT = 12
DEFAULT CHARACTER SET = utf8mb4
COLLATE = utf8mb4_unicode_ci;


-- -----------------------------------------------------
-- Table `Client_cards`.`appointment_services`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `Client_cards`.`appointment_services` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `appointment_id` INT NOT NULL,
  `service_id` INT NOT NULL,
  `teeth_numbers` INT NOT NULL,
  `status` DATETIME NULL DEFAULT NULL,
  `photo_tooth` VARCHAR(225) NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  INDEX `appointment_id` (`appointment_id` ASC) VISIBLE,
  INDEX `service_id` (`service_id` ASC) VISIBLE,
  CONSTRAINT `appointment_services_ibfk_1`
    FOREIGN KEY (`appointment_id`)
    REFERENCES `Client_cards`.`appointments` (`id`)
    ON DELETE CASCADE
    ON UPDATE CASCADE,
  CONSTRAINT `appointment_services_ibfk_2`
    FOREIGN KEY (`service_id`)
    REFERENCES `Client_cards`.`services` (`id`)
    ON DELETE CASCADE
    ON UPDATE CASCADE)
ENGINE = InnoDB
AUTO_INCREMENT = 34
DEFAULT CHARACTER SET = utf8mb4
COLLATE = utf8mb4_unicode_ci;


SET SQL_MODE=@OLD_SQL_MODE;
SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS;
SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS;

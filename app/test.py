import unittest
from db_manipulation import mydb

class TestMySQL(unittest.TestCase):
    def setUp(self):
        self.db = mydb

    def test_add_patient(self):
        name = "Тестовий пацієнт"
        phone = "+380991234567"
        self.db.add_patients(name, phone)

        patient_id = self.db.select_data_patients_by_name(name)[0][0]
        patient_data = self.db.select_data_patients_by_id(patient_id)

        self.assertEqual(patient_data[0][1], name)
        self.assertEqual(patient_data[0][2], phone)

        self.db.del_patients(patient_id)

    '''def test_update_patient(self):
        name = "Тестовий пацієнт"
        phone = "+380991234567"
        new_name = "Оновлений тестовий пацієнт"
        new_phone = "+380678901234"

        self.db.add_patients(name, phone)
        patient_id = self.db.select_data_patients_by_name(name)[0][0]

        self.db.update_patients_by_id(new_name, new_phone, patient_id)

        patient_data = self.db.select_data_patients_by_id(patient_id)[0]

        self.assertEqual(patient_data[0], new_name)
        self.assertEqual(patient_data[1], new_phone)

        self.db.del_patients(patient_id)

    def test_delete_patient(self):
        name = "Тестовий пацієнт"
        phone = "+380991234567"

        self.db.add_patients(name, phone)
        patient_id = self.db.select_data_patients_by_name(name)[0][0]

        self.db.del_patients(patient_id)

        patient_data = self.db.select_data_patients_by_id(patient_id)
        self.assertEqual(len(patient_data), 0)'''


if __name__ == '__main__':
    unittest.main()

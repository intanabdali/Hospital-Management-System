import enum

class UserRole(str, enum.Enum):
    ADMIN = "admin"
    DOCTOR = "doctor"
    PATIENT = "patient"
    RECEPTIONIST = "receptionist"

class AppointmentStatus(str, enum.Enum):
    SCHEDULED = "scheduled"
    COMPLETED = "completed"
    CANCELLED = "cancelled"

class AdmissionStatus(str, enum.Enum):
    ADMITTED = "admitted"
    DISCHARGED = "discharged"

class LabOrderStatus(str, enum.Enum):
    ORDERED = "ordered"
    COMPLETED = "completed"
    CANCELLED = "cancelled"

class BillStatus(str, enum.Enum):
    UNPAID = "unpaid"
    PARTIALLY_PAID = "partially_paid"
    PAID = "paid"
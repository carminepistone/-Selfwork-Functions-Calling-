from datetime import datetime
from typing import Optional


class ServiceInfoTool:
    def __init__(self):
        self.services = {
            "visita_generale": {
                "name": "Visita Medica Generale",
                "description": "Visita di medicina generale per diagnosi e prevenzione",
                "duration": "30 minuti",
                "price": 50.00
            },
            "visita_cardiologica": {
                "name": "Visita Cardiologica",
                "description": "Valutazione specialistica del sistema cardiovascolare",
                "duration": "45 minuti",
                "price": 120.00
            },
            "visita_dermatologica": {
                "name": "Visita Dermatologica",
                "description": "Diagnosi e trattamento delle patologie della pelle",
                "duration": "30 minuti",
                "price": 100.00
            },
            "ecografia_addominale": {
                "name": "Ecografia Addominale",
                "description": "Esame ecografico degli organi addominali",
                "duration": "20 minuti",
                "price": 80.00
            },
            "elettrocardiogramma": {
                "name": "Elettrocardiogramma (ECG)",
                "description": "Registrazione dell'attività elettrica del cuore",
                "duration": "15 minuti",
                "price": 40.00
            },
            "visita_ortopedica": {
                "name": "Visita Ortopedica",
                "description": "Valutazione specialistica dell'apparato muscolo-scheletrico",
                "duration": "40 minuti",
                "price": 110.00
            },
            "analisi_del_sangue": {
                "name": "Analisi del Sangue",
                "description": "Esami ematochimici di base e specialistici",
                "duration": "10 minuti",
                "price": 35.00
            },
            "visita_oculistica": {
                "name": "Visita Oculistica",
                "description": "Valutazione della vista e delle patologie oculari",
                "duration": "30 minuti",
                "price": 90.00
            }
        }

    def get_info(self, service_name: str) -> str:
        service = self.services.get(service_name.lower().replace(" ", "_"))
        if not service:
            context = list(self.services.keys())
            return f"Prestazione non trovata. Ecco le prestazioni disponibili: {context}"
        return (f"Prestazione: {service['name']}\n"
                f"Descrizione: {service['description']}\n"
                f"Durata: {service['duration']}\n"
                f"Prezzo: €{service['price']:.2f}")


class ScheduleTool:
    def __init__(self):
        self.slots = [
            {
                "service_name": "Visita Medica Generale",
                "date": "2026-05-10",
                "time": "09:00",
                "spots_available": 5
            },
            {
                "service_name": "Visita Cardiologica",
                "date": "2026-05-12",
                "time": "10:30",
                "spots_available": 3
            },
            {
                "service_name": "Visita Dermatologica",
                "date": "2026-05-14",
                "time": "11:00",
                "spots_available": 4
            },
            {
                "service_name": "Ecografia Addominale",
                "date": "2026-05-15",
                "time": "08:30",
                "spots_available": 2
            },
            {
                "service_name": "Elettrocardiogramma (ECG)",
                "date": "2026-05-16",
                "time": "14:00",
                "spots_available": 8
            },
            {
                "service_name": "Visita Ortopedica",
                "date": "2026-05-20",
                "time": "15:00",
                "spots_available": 3
            },
            {
                "service_name": "Analisi del Sangue",
                "date": "2026-05-21",
                "time": "07:30",
                "spots_available": 10
            },
            {
                "service_name": "Visita Oculistica",
                "date": "2026-05-22",
                "time": "16:00",
                "spots_available": 2
            },
            {
                "service_name": "Visita Medica Generale",
                "date": "2026-06-01",
                "time": "09:00",
                "spots_available": 6
            },
            {
                "service_name": "Visita Cardiologica",
                "date": "2026-06-05",
                "time": "11:00",
                "spots_available": 2
            }
        ]

    def get_slots(self, service_name: Optional[str] = None,
                  start_date: Optional[str] = None) -> str:
        filtered = self.slots

        if service_name:
            filtered = [s for s in filtered
                        if s["service_name"].lower() == service_name.lower()]
        if start_date:
            filtered = [s for s in filtered
                        if s["date"] >= start_date]

        if not filtered:
            return f"Nessuno slot trovato per i criteri specificati. Ecco tutti gli slot disponibili: {self.slots}"

        result = "Prossimi appuntamenti disponibili:\n"
        for s in filtered:
            result += (f"- {s['service_name']}: {s['date']} alle {s['time']}, "
                       f"Posti disponibili: {s['spots_available']}\n")
        return result


class BookingTool:
    def __init__(self):
        self.available_slots = [
            {"doctor_id": "D001", "doctor_name": "Dott. Russo",       "specialty": "Medicina Generale",  "date": "2026-05-10", "time": "09:00"},
            {"doctor_id": "D002", "doctor_name": "Dott.ssa Marino",   "specialty": "Cardiologia",         "date": "2026-05-12", "time": "10:30"},
            {"doctor_id": "D003", "doctor_name": "Dott. Esposito",    "specialty": "Dermatologia",        "date": "2026-05-14", "time": "11:00"},
            {"doctor_id": "D004", "doctor_name": "Dott.ssa Ferrara",  "specialty": "Radiologia",          "date": "2026-05-15", "time": "08:30"},
            {"doctor_id": "D005", "doctor_name": "Dott. Ricci",       "specialty": "Cardiologia",         "date": "2026-05-16", "time": "14:00"},
            {"doctor_id": "D006", "doctor_name": "Dott.ssa Conti",    "specialty": "Ortopedia",           "date": "2026-05-20", "time": "15:00"},
            {"doctor_id": "D007", "doctor_name": "Dott. Colombo",     "specialty": "Medicina Generale",   "date": "2026-05-21", "time": "07:30"},
            {"doctor_id": "D008", "doctor_name": "Dott.ssa Mancini",  "specialty": "Oculistica",          "date": "2026-05-22", "time": "16:00"},
            {"doctor_id": "D009", "doctor_name": "Dott. Lombardi",    "specialty": "Medicina Generale",   "date": "2026-06-01", "time": "09:00"},
            {"doctor_id": "D010", "doctor_name": "Dott.ssa Barbieri", "specialty": "Cardiologia",         "date": "2026-06-05", "time": "11:00"},
        ]

    def book_appointment(self, date: str, time: str,
                         doctor_id: Optional[str] = None) -> str:
        available = [s for s in self.available_slots
                     if s["date"] == date and s["time"] == time]

        if doctor_id:
            available = [s for s in available
                         if s["doctor_id"] == doctor_id]

        if not available:
            return (f"Mi dispiace, nessuna disponibilità trovata per la data e l'ora specificate. "
                    f"Ecco tutte le disponibilità attuali: {self.available_slots}")

        slot = available[0]
        return (f"Prenotazione confermata con {slot['doctor_name']} "
                f"({slot['specialty']}) per il {slot['date']} alle {slot['time']}")
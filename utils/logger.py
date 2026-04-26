import logging
import os
from datetime import datetime

def get_logger(name="ParkingAutomation"):
    # יצירת תיקיית logs אם היא לא קיימת
    log_dir = os.path.join(os.path.dirname(__file__), '..', 'logs')
    os.makedirs(log_dir, exist_ok=True)
    
    # שם הקובץ יכלול תאריך ושעה כדי לא לדרוס ריצות קודמות
    log_file = os.path.join(log_dir, f"test_run_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log")
    
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    
    # מניעת כפילויות של לוגים אם הפונקציה נקראת פעמיים
    if not logger.handlers:
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        
        # כתיבה לקובץ
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setFormatter(formatter)
        
        # כתיבה לקונסול
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
        
    return logger
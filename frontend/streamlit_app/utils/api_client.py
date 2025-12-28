# frontend/streamlit_app/utils/api_client.py

import requests
from typing import Optional, Dict, Any, List
import streamlit as st


class APIClient:
    """Client for interacting with the FastAPI backend."""
    
    def __init__(self, base_url: str = "http://localhost:8000/api/v1"):
        self.base_url = base_url
        self.access_token: Optional[str] = None
        self.refresh_token: Optional[str] = None
    
    def _get_headers(self) -> Dict[str, str]:
        """Get headers with authentication token."""
        headers = {"Content-Type": "application/json"}
        if self.access_token:
            headers["Authorization"] = f"Bearer {self.access_token}"
        return headers
    
    def login(self, email: str, password: str) -> bool:
        """Login user and store tokens."""
        try:
            response = requests.post(
                f"{self.base_url}/auth/login",
                json={"email": email, "password": password}
            )
            
            if response.status_code == 200:
                data = response.json()
                self.access_token = data["access_token"]
                self.refresh_token = data["refresh_token"]
                return True
            return False
        except Exception as e:
            st.error(f"Login error: {str(e)}")
            return False
    
    def register(self, email: str, username: str, password: str, full_name: str = "") -> bool:
        """Register new user."""
        try:
            response = requests.post(
                f"{self.base_url}/auth/register",
                json={
                    "email": email,
                    "username": username,
                    "password": password,
                    "full_name": full_name
                }
            )
            
            if response.status_code == 201:
                data = response.json()
                self.access_token = data["access_token"]
                self.refresh_token = data["refresh_token"]
                return True
            return False
        except Exception as e:
            st.error(f"Registration error: {str(e)}")
            return False
    
    def logout(self):
        """Clear authentication tokens."""
        self.access_token = None
        self.refresh_token = None
    
    def add_health_metrics(self, data: Dict[str, Any]) -> Optional[Dict]:
        """Add new health metrics."""
        try:
            response = requests.post(
                f"{self.base_url}/health/metrics",
                json=data,
                headers=self._get_headers()
            )
            
            if response.status_code == 201:
                return response.json()
            return None
        except Exception as e:
            st.error(f"Error adding health metrics: {str(e)}")
            return None
    
    def get_health_metrics(self, limit: int = 50) -> List[Dict]:
        """Get user's health metrics."""
        try:
            response = requests.get(
                f"{self.base_url}/health/metrics",
                params={"limit": limit},
                headers=self._get_headers()
            )
            
            if response.status_code == 200:
                return response.json()
            return []
        except Exception as e:
            st.error(f"Error fetching health metrics: {str(e)}")
            return []
    
    def analyze_health_data(self) -> Optional[Dict]:
        """Analyze latest health data."""
        try:
            response = requests.post(
                f"{self.base_url}/health/analyze",
                headers=self._get_headers()
            )
            
            if response.status_code == 200:
                return response.json()
            return None
        except Exception as e:
            st.error(f"Error analyzing health data: {str(e)}")
            return None
    
    def analyze_symptoms(self, symptoms: str, severity: str, duration: str) -> Optional[Dict]:
        """Analyze symptoms."""
        try:
            response = requests.post(
                f"{self.base_url}/symptoms/analyze",
                json={
                    "symptoms": symptoms,
                    "severity": severity,
                    "duration": duration
                },
                headers=self._get_headers()
            )
            
            if response.status_code == 201:
                return response.json()
            return None
        except Exception as e:
            st.error(f"Error analyzing symptoms: {str(e)}")
            return None
    
    def get_symptom_history(self, limit: int = 20) -> List[Dict]:
        """Get symptom history."""
        try:
            response = requests.get(
                f"{self.base_url}/symptoms/history",
                params={"limit": limit},
                headers=self._get_headers()
            )
            
            if response.status_code == 200:
                return response.json()
            return []
        except Exception as e:
            st.error(f"Error fetching symptom history: {str(e)}")
            return []
    
    def generate_recommendations(self, goals: str = "") -> Optional[Dict]:
        """Generate personalized recommendations."""
        try:
            response = requests.post(
                f"{self.base_url}/recommendations/generate",
                params={"goals": goals},
                headers=self._get_headers()
            )
            
            if response.status_code == 200:
                return response.json()
            return None
        except Exception as e:
            st.error(f"Error generating recommendations: {str(e)}")
            return None
        
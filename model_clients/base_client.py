#!/usr/bin/env python3
"""
Base model client interface for conversation analysis
Provides a common interface for all AI model clients
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
import json
import time
from datetime import datetime


class BaseModelClient(ABC):
    """Abstract base class for all model clients"""
    
    def __init__(self, model_name: str):
        self.model_name = model_name
        self.initialized = False
    
    @abstractmethod
    def initialize(self) -> bool:
        """Initialize the model client"""
        pass
    
    @abstractmethod
    def analyze_conversation(self, prompt: str, transcript: str) -> str:
        """Analyze conversation using the model"""
        pass
    
    @abstractmethod
    def test_connection(self) -> bool:
        """Test if the model is accessible"""
        pass
    
    # def parse_json_response(self, response_text: str) -> Optional[Dict[str, Any]]:
    #     """Parse JSON response from model"""
    #     try:
    #         # Clean the response
    #         cleaned = response_text.strip()
            
    #         # Try to extract JSON from response
    #         if '{' in cleaned and '}' in cleaned:
    #             start = cleaned.find('{')
    #             end = cleaned.rfind('}') + 1
    #             json_str = cleaned[start:end]
                
    #             # Try to parse the JSON
    #             parsed = json.loads(json_str)
                
    #             # Validate the structure
    #             if isinstance(parsed, dict) and 'Value' in parsed:
    #                 return parsed
    #             else:
    #                 return None
    #         else:
    #             return None
                
    #     except json.JSONDecodeError:
    #         return None
    #     except Exception:
    #         return None
    
    def parse_json_response(self, response_text: str) -> Optional[Dict[str, Any]]:
        """Parse JSON response from model, tolerant of formatting issues and with fallback."""
        import re

        if not response_text:
            return None

        try:
            cleaned = response_text.strip()

            # Remove markdown fences
            cleaned = re.sub(r"^```(json)?", "", cleaned, flags=re.IGNORECASE).strip("`\n ")

            # Extract JSON block
            match = re.search(r"\{.*\}", cleaned, re.DOTALL)
            if match:
                json_str = match.group(0)
                json_str = re.sub(r",\s*([}\]])", r"\1", json_str)  # remove trailing commas
                parsed = json.loads(json_str)

                # Normalize
                if isinstance(parsed, dict):
                    value = parsed.get("Value")
                    evidence = parsed.get("Evidence") or parsed.get("Details") or ""
                    if value in ("Met", "Not Met"):
                        return {"Value": value, "Evidence": str(evidence)}
            
            # --- Fallback: detect keywords in plain text ---
            lowered = cleaned.lower()
            if "not met" in lowered:
                return {"Value": "Not Met", "Evidence": cleaned[:200]}
            if "met" in lowered:
                return {"Value": "Met", "Evidence": cleaned[:200]}

            return None

        except Exception as e:
            print(f"⚠️ JSON parse failed: {e}\nRaw: {response_text[:200]}")
            # Try fallback anyway
            if "not met" in response_text.lower():
                return {"Value": "Not Met", "Evidence": response_text[:200]}
            if "met" in response_text.lower():
                return {"Value": "Met", "Evidence": response_text[:200]}
            return None


    def get_model_info(self) -> Dict[str, Any]:
        """Get model information"""
        return {
            'model_name': self.model_name,
            'initialized': self.initialized,
            'timestamp': datetime.now().isoformat()
        }
    
    def __str__(self) -> str:
        return f"{self.model_name}Client"
    
    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(model_name='{self.model_name}')"

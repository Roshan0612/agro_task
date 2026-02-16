"""
Error handling utilities and custom exceptions
"""
import logging
from typing import Optional, Dict, Any
from functools import wraps

logger = logging.getLogger(__name__)


class ApplicationError(Exception):
    """Base exception for application errors"""
    
    def __init__(
        self,
        message: str,
        error_code: Optional[str] = None,
        details: Optional[Dict[str, Any]] = None
    ):
        self.message = message
        self.error_code = error_code or "UNKNOWN_ERROR"
        self.details = details or {}
        super().__init__(self.message)


class ValidationError(ApplicationError):
    """Raised when validation fails"""
    
    def __init__(self, message: str, field: Optional[str] = None):
        super().__init__(
            message=message,
            error_code="VALIDATION_ERROR",
            details={"field": field} if field else {}
        )


class DatabaseError(ApplicationError):
    """Raised when database operation fails"""
    
    def __init__(self, message: str, operation: Optional[str] = None):
        super().__init__(
            message=message,
            error_code="DATABASE_ERROR",
            details={"operation": operation} if operation else {}
        )


class ExternalServiceError(ApplicationError):
    """Raised when external service call fails"""
    
    def __init__(self, message: str, service: str, status_code: Optional[int] = None):
        super().__init__(
            message=message,
            error_code="EXTERNAL_SERVICE_ERROR",
            details={"service": service, "status_code": status_code}
        )


def handle_errors(func):
    """
    Decorator for handling errors with logging
    
    Usage:
        @handle_errors
        def my_function():
            # function code
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        
        except ValidationError as e:
            logger.error(f"Validation error in {func.__name__}: {e.message}")
            raise
        
        except DatabaseError as e:
            logger.error(f"Database error in {func.__name__}: {e.message}")
            raise
        
        except ExternalServiceError as e:
            logger.error(
                f"External service error in {func.__name__}: {e.message} "
                f"(Service: {e.details.get('service')})"
            )
            raise
        
        except Exception as e:
            logger.exception(f"Unexpected error in {func.__name__}: {e}")
            raise ApplicationError(
                message="An unexpected error occurred",
                error_code="INTERNAL_ERROR",
                details={"original_error": str(e)}
            )
    
    return wrapper


class ErrorHandler:
    """Centralized error handling"""
    
    @staticmethod
    def handle_exception(error: Exception) -> Dict[str, Any]:
        """
        Handle various exception types and return standardized error response
        
        Args:
            error: The exception to handle
            
        Returns:
            Dictionary with error information
        """
        if isinstance(error, ApplicationError):
            return {
                "error": error.error_code,
                "message": error.message,
                "details": error.details
            }
        
        # Log unexpected errors
        logger.exception(f"Unhandled exception: {error}")
        
        return {
            "error": "INTERNAL_ERROR",
            "message": "An unexpected error occurred",
            "details": {}
        }
    
    @staticmethod
    def log_error(
        error: Exception,
        context: Optional[Dict[str, Any]] = None
    ):
        """
        Log error with context information
        
        Args:
            error: The exception to log
            context: Additional context information
        """
        context_str = f" Context: {context}" if context else ""
        
        if isinstance(error, ApplicationError):
            logger.error(
                f"[{error.error_code}] {error.message}"
                f"{context_str} Details: {error.details}"
            )
        else:
            logger.exception(f"Unexpected error: {error}{context_str}")


# Example usage
@handle_errors
def process_user_data(user_id: int, data: dict):
    """Example function with error handling"""
    if not data.get("email"):
        raise ValidationError("Email is required", field="email")
    
    # Simulate database operation
    if user_id < 0:
        raise DatabaseError("Invalid user ID", operation="user_lookup")
    
    return {"success": True, "user_id": user_id}

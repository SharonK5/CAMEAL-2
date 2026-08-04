# security/orchestration/security_orchestrator.py

from security.authentication import default_authentication_service
from security.authorization import default_authorization_service
from security.identity import identity_repository
from security.policy import policy_engine
from security.audit import audit_logger

class SecurityGateway:
    def process_request(self, request):
        # 1. Authenticate
        principal = auth_service.authenticate(request.headers)
        
        # 2. Fetch identity details
        identity = identity_repo.get_by_id(principal.id)
        
        # 3. Authorize (checks policy engine internally)
        decision = auth_service.authorize(identity, request.action, request.resource)
        
        # 4. Audit the decision
        audit_logger.log(request, identity, decision)
        
        # 5. Forward to Kernel or reject
        if decision.allowed:
            return self.forward_to_kernel(request)
        else:
            raise SecurityException("Access Denied")

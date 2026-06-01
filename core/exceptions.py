
class SKPAIException(Exception):

    def __init__(self, message: str):
        self.message = message
        super().__init__(self.message)


class AuthenticationError(SKPAIException):
    pass


class AuthorizationError(SKPAIException):
    pass


class AIProviderError(SKPAIException):
    pass


class DatabaseError(SKPAIException):
    pass


class AutomationError(SKPAIException):
    pass


class VoiceEngineError(SKPAIException):
    pass


class PluginError(SKPAIException):
    pass

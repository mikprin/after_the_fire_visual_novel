# Define trust thresholds for different dialog tiers
define TRUST_LOW = 20
define TRUST_MEDIUM = 50
define TRUST_HIGH = 80
define TRUST_MAX = 100

# Trust categories for cleaner code
define trust_levels = {
    "stranger": 0,
    "acquaintance": 20,
    "friend": 50,
    "close_friend": 80,
    "best_friend": 100
}

# ===================================================
# 2. HELPER FUNCTIONS FOR TRUST CHECKS
# ===================================================

init python:
    def get_trust_level(character_trust):
        """Returns the trust level name based on numeric trust value"""
        if character_trust >= trust_levels["best_friend"]:
            return "best_friend"
        elif character_trust >= trust_levels["close_friend"]:
            return "close_friend"
        elif character_trust >= trust_levels["friend"]:
            return "friend"
        elif character_trust >= trust_levels["acquaintance"]:
            return "acquaintance"
        else:
            return "stranger"
    
    def can_ask_personal_question(character_trust):
        """Check if trust is sufficient for personal questions"""
        return character_trust >= TRUST_MEDIUM
    
    def can_share_secret(character_trust):
        """Check if trust is sufficient for sharing secrets"""
        return character_trust >= TRUST_HIGH
    
    def unlock_intimate_dialog(character_trust):
        """Check if trust is sufficient for intimate conversations"""
        return character_trust >= TRUST_MAX



# label alice_conversation_basic:
#     scene bg park
#     show alice neutral at center
    
#     alice "Hey! How are you doing today?"
    
#     menu:
#         "I'm doing well, thanks!":
#             $ alice_trust += 2
#             alice "That's great to hear!"
        
#         "Could be better, honestly.":
#             $ alice_trust += 5  # Honesty builds more trust
#             alice "I'm sorry to hear that. Want to talk about it?"
        
#         # Trust-gated option - only appears if trust is sufficient
#         "Actually, I've been thinking about what you said yesterday..." if alice_trust >= TRUST_LOW:
#             $ alice_trust += 3
#             alice "Oh, you remember that? I'm glad you were listening."
        
#         # Higher trust option
#         "I've been having some personal problems..." if alice_trust >= TRUST_MEDIUM:
#             jump alice_personal_conversation
        
#         # Highest trust option
#         "I need to tell you something important..." if alice_trust >= TRUST_HIGH:
#             jump alice_secret_conversation

#     return

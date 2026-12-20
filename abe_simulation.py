from cryptography.fernet import Fernet
import time

# -------------------------------
# Attribute Authority
# -------------------------------
class AttributeAuthority:
    def __init__(self):
        self.users = {}

    def register_user(self, username, attributes):
        self.users[username] = attributes
        print(f"[INFO] User '{username}' registered with attributes {attributes}")

    def get_attributes(self, username):
        return self.users.get(username, [])


# -------------------------------
# Data Owner
# -------------------------------
class DataOwner:
    def __init__(self):
        self.key = Fernet.generate_key()
        self.cipher = Fernet(self.key)

    def encrypt_data(self, data, policy):
        start = time.time()

        encrypted_data = self.cipher.encrypt(data.encode())

        end = time.time()
        print(f"[ENCRYPTION TIME]: {(end-start)*1000:.2f} ms")

        return {
            "ciphertext": encrypted_data,
            "policy": policy,
            "key": self.key
        }


# -------------------------------
# Access Policy Check
# -------------------------------
def check_policy(user_attributes, policy):
    # Policy example: ["Doctor", "Cardiology"]
    return all(attr in user_attributes for attr in policy)


# -------------------------------
# User (Decryptor)
# -------------------------------
class User:
    def __init__(self, username, authority):
        self.username = username
        self.authority = authority

    def decrypt_data(self, encrypted_package):
        attributes = self.authority.get_attributes(self.username)
        policy = encrypted_package["policy"]

        print(f"\n[ACCESS REQUEST] {self.username}")
        print("User Attributes:", attributes)
        print("Required Policy:", policy)

        if check_policy(attributes, policy):
            start = time.time()

            cipher = Fernet(encrypted_package["key"])
            decrypted = cipher.decrypt(encrypted_package["ciphertext"])

            end = time.time()
            print(f"[DECRYPTION TIME]: {(end-start)*1000:.2f} ms")
            print("[ACCESS GRANTED]")
            print("Decrypted Data:", decrypted.decode())
        else:
            print("[ACCESS DENIED]")


# -------------------------------
# MAIN SIMULATION
# -------------------------------
if __name__ == "__main__":

    # Step 1: Setup Authority
    AA = AttributeAuthority()

    # Step 2: Register Users
    AA.register_user("Alice", ["Doctor", "Cardiology"])
    AA.register_user("Bob", ["Nurse", "Emergency"])
    AA.register_user("Charlie", ["Manager", "Finance"])

    # Step 3: Data Owner Encrypts Data
    owner = DataOwner()

    policy = ["Doctor", "Cardiology"]  # Access Policy
    data = "Patient Medical Record: Confidential"

    encrypted_package = owner.encrypt_data(data, policy)

    # Step 4: Users Try to Access
    user1 = User("Alice", AA)
    user2 = User("Bob", AA)

    user1.decrypt_data(encrypted_package)   # Should succeed
    user2.decrypt_data(encrypted_package)   # Should fail

# 🔐 Attribute-Based Encryption Technique for Data Confidentiality

## 📌 Project Overview

This project demonstrates an Attribute-Based Encryption (ABE)-inspired approach to secure data sharing and confidentiality using Python.

The system assigns attributes to registered users and checks whether their attributes satisfy a predefined access policy before allowing them to access encrypted data.

The main objective is to prevent unauthorized access and demonstrate attribute-based access control for protecting confidential information.

## 🎯 Objectives

- To understand the concept of Attribute-Based Encryption.
- To implement attribute-based access control using Python.
- To register users and assign attributes.
- To encrypt confidential data.
- To verify user attributes against access policies.
- To allow authorized users to access decrypted data.
- To deny access to unauthorized users.

## 🛠️ Technologies Used

- Python
- Cryptography library
- Fernet Symmetric Encryption
- Time module

## ⚙️ Project Features

1. **User Registration:** Register users with specific attributes such as Doctor, Cardiology, Nurse and Emergency.
2. **Attribute Management:** Store and retrieve user attributes.
3. **Data Encryption:** Encrypt confidential information using Fernet encryption.
4. **Access Policy Verification:** Check whether the user's attributes match the required policy.
5. **Access Control:** Grant access to authorized users and deny access to unauthorized users.
6. **Performance Measurement:** Measure encryption and decryption time.

## 🔄 Working Process

1. Initialize the Attribute Authority.
2. Register users and assign attributes.
3. The Data Owner defines an access policy.
4. Encrypt the confidential data.
5. Users request access to the encrypted data.
6. The system checks the user's attributes against the access policy.
7. If the attributes match, access is granted; otherwise, access is denied.

## 💻 Installation and Execution

**Step 1: Install Python**

Install Python on your system.

**Step 2: Install the required library**

```bash
pip install cryptography
```

**Step 3: Run the Python program**

```bash
python abe_simulation.py
```

## 📊 Sample Output

The system demonstrates user registration, attribute verification, encryption and access control.

- Alice has the required attributes and is granted access.
- Bob does not satisfy the required access policy and is denied access.

## 📁 Project Structure

```text
attribute-based-encryption/
│
├── README.md
├── abe_simulation.py
│
└── results/
    ├── README.md
    └── abe_system_output.png
```

## 🚀 Future Enhancements

- Implement a complete Ciphertext-Policy Attribute-Based Encryption (CP-ABE) algorithm.
- Integrate cloud storage for secure data sharing.
- Add a graphical user interface.
- Implement multiple access policies.
- Improve key management and user authentication.

## ⚠️ Implementation Note

This project is an educational simulation of attribute-based access control. It uses Fernet symmetric encryption and a separate attribute-policy verification mechanism. It is not a full cryptographic CP-ABE implementation and is not intended for production use.

## 📝 Conclusion

This project demonstrates how user attributes and access policies can be used to control access to encrypted information. It provides an educational understanding of secure data sharing, encryption and confidentiality using Python.

---

import pickle
from Crypto.Cipher import AES
from base64 import b64encode, b64decode


__all__ = "encrypt", "decrypt"

BLOCK_SIZE = 16
INTERRUPT = b'\0'  # something impossible to put in a string
PADDING = b'\1'


def pad(data):
    pass


def strip(data):
    pass


def create_cipher(key, seed):
    pass


def encrypt(plaintext_data, key, seed):
    pass


def decrypt(encrypted_data, key, seed):
    pass

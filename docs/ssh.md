# Secure Shell (SSH)

## What is SSH?

SSH is a network protocol that allows a client to securely connect to a remote server and execute commands

## Client and Server

- **Client**: Program requesting a connection
- **Server**: Program listening for and accepting authorized connections

## SSH Keys

SSH uses public and private key pairs to verify identities. 

- Public keys can be shared
- Private keys must be secret

## How SSH Works

1. The client requests a connection to the server.
2. The server sends its public host key and creates a digital signature by combing connection-specific data with its private key using a signing algorithm. 
3. The client uses the server's public key to verify the signature, proving that the server has its private key. It checks known-hosts to ensure that the server is trusted. 
4. Both sides establish an encrypted communication channel. 
5. The client presents its public user key and the server checks authorized keys to see if it is permitted. 
6. The client signs authentication data with its private key and the server verifies the signature with the client's public key. 
7. If authentication succeeds, then access is granted.

## Usage in Kairo

KAIRO uses Paramiko to establish SSH connections and retrieve infrastructure information from remote servers.
import java.io.*;

class UserProfile implements Serializable {
    private static final long serialVersionUID = 1L;
    public String username;
    public String role;

    public UserProfile(String username, String role) {
        this.username = username;
        this.role = role;
    }

    private void readObject(ObjectInputStream ois) throws ClassNotFoundException, IOException {
        ois.defaultReadObject();
        System.out.println("[*] Deserialised profile for user: " + username + " (" + role + ")");
        if ("admin".equalsIgnoreCase(role)) {
            System.out.println("[+] Privilege escalation confirmed: Administrative access granted.");
        }
    }
}

public class VulnerableApp {
    public static void main(String[] args) {
        if (args.length < 1) {
            System.out.println("Usage: java VulnerableApp <path-to-serialized-payload>");
            return;
        }

        File payloadFile = new File(args[0]);
        if (!payloadFile.exists()) {
            System.err.println("[-] Error: Payload file not found.");
            return;
        }

        try (FileInputStream fis = new FileInputStream(payloadFile);
             ObjectInputStream ois = new ObjectInputStream(fis)) {
            System.out.println("[*] Processing incoming object stream...");
            ois.readObject();
        } catch (Exception e) {
            System.err.println("[-] Deserialisation failed: " + e.getMessage());
        }
    }
}

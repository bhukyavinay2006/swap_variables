import java.util.scanner;
public class Reverse {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.println("Enter String to reverse: ");
        String str = sc.nextLine();
        for (int i=str.length()-1;i>=0;i--) {
            System.out.println(str.charAt(i));
        }
        sc.close();

    }
}
package mat;
public class Fn{
    public static void matrizOriginal(int[][] m) {
        for (int i = 0; i < m.length; i++) {
            for (int j = 0; j < m[0].length; j++) {
                int a = m[i][j];
                System.out.printf("%-12.2f", "Matriz 1", a);
            }
        }
    }
    public static void transpuesta(int[][] m) {
        for (int i = 0; i < m.length; i++) {
            for (int j = 0; j < m[0].length; j++) {
                int a = m[j][i];
                System.out.printf("%-12.2f", "Matriz 2", a);
            }
        }
    }

}

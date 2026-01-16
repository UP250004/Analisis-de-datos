public class bup250004_matrices{
    public static void main(String ... args) {
        // Datos del problema
        String[] nombres = { "Ana", "Luis", "Carlos", "Marta" };
        String[] materias = { "Matematicas", "Fisica", "Quimica", "Biologia"};
        double[][] calificaciones = {
                { 10, 9, 8, 7},
                { 9, 7, 6, 8},
                { 8, 9, 5, 9},
                { 7, 8, 9, 10}
        };
        int F = (calificaciones.length);
        int C = (calificaciones[0].length);
        System.out.printf("%-15s", " ");
        for (String materia : materias) {
            System.out.printf("%-15s", materia);
        }//ciclo para imprimir primero el nombre de las materias
        System.out.printf("%-15s%n", "Promedio");
        double[] sumaMaterias = new double[materias.length];
        for (int i = 0; i < nombres.length; i++) {
            System.out.printf("%-15s", nombres[i]);
            double sumaAlumno = 0;
            for (int j = 0; j < calificaciones[i].length; j++) {
                double nota = calificaciones[i][j];
                System.out.printf("%-15.2f", nota); 
                sumaAlumno += nota;
                sumaMaterias[j] += nota;
            }
            double promedioAlumno = sumaAlumno / materias.length;
            System.out.printf("%-15.2f%n", promedioAlumno);
        }
        System.out.printf("%-15s", "Promedio");
        for (int j = 0; j < sumaMaterias.length; j++) {
            double promedioMateria = sumaMaterias[j] / nombres.length;
            System.out.printf("%-15.2f", promedioMateria);
        }
    }//fin de main
}//fin de clase

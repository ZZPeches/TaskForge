#include <stdio.h>
#include "calculo.h"

float calcular_pi(int numero_iteraciones) {
    float pi = 0.0;
    int i;

    for (i = 0; i < numero_iteraciones; i++) {
        if (i % 2 == 0) {
            pi += 1.0 / (2 * i + 1);
        } else {
            pi -= 1.0 / (2 * i + 1);
        }
    }

    pi *= 4.0;

    return pi;
}
def pregunta_1(numVuelosDeIDa: int, numVuelosDeRegreso:
int) -> float:
    paga_total_pasajeros = 180 * 22.5
    totalvuelosida = numVuelosDeIDa * paga_total_pasajeros
    totavuelosregreso = numVuelosDeRegreso * paga_total_pasajeros
    # Tu solución inicia aquí
    cantidad = totalvuelosida + totavuelosregreso
    return cantidad
    # Tu solución termina aquí. Recuerda retornar lo que hayas calculado.

def pregunta_2(anguloEnRadianes: float) -> float:
    # Tu solución inicia aquí
        grado = round(anguloEnRadianes * (180 / 3.1415), 2  )
        anguloEnSexagesimales = grado
        return anguloEnSexagesimales
    # Tu solución termina aquí. Recuerda retornar lo que hayas calculado.

def pregunta_3(magnitud: float) -> str:
    # Tu solución inicia aquí
    if magnitud < 2:
        TipoDeSismo = "Micro"
    elif magnitud >= 2 and magnitud < 3:
        TipoDeSismo = "Muy Menor"
    elif magnitud >= 3 and magnitud < 4:
        TipoDeSismo = "Menor"
    elif magnitud >= 4 and magnitud < 5:
        TipoDeSismo = "Ligero"
    elif magnitud >= 5 and magnitud < 6:
        TipoDeSismo = "Moderado"
    elif magnitud >= 6 and magnitud < 7:
        TipoDeSismo = "Fuerte"
    elif magnitud >= 7 and magnitud < 8:
        TipoDeSismo = "Mayor"
    elif magnitud >= 8 and magnitud < 10:
        TipoDeSismo = "Cataclismo"
    else:
        TipoDeSismo = "Meteorico"

    return "El sismo es " + TipoDeSismo
    # Tu solución termina aquí. Recuerda retornar lo que hayas calculado.
print(pregunta_3(5.0))
def pregunta_4(peso: float, altura: float) -> str:
    # Tu solución inicia aquí
    IMC = peso / (altura * altura)
    if IMC < 18.5:
        tipoDePeso = "Bajo Peso"
    elif IMC >= 18.5 and IMC < 25:
        tipoDePeso = "un peso normal"
    elif IMC >= 25 and IMC < 30:
        tipoDePeso = "Sobrepeso"
    elif IMC >= 30 and IMC < 35:
        tipoDePeso = "Obesidad Leve"
    elif IMC >= 35 and IMC < 40:
        tipoDePeso = "Obesidad Media"
    elif IMC >= 40:
        tipoDePeso = "Obesidad Morbida"
    return "Ud tiene " + tipoDePeso
    # Tu solución termina aquí. Recuerda retornar lo que hayas calculado.
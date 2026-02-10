from typing import List, Dict, Union

class CalculadoraPrestamo:
    """
    Clase encargada de la lógica financiera.
    Aplica el método francés de amortización.
    """
    
    def __init__(self, monto: float, tasa_anual: float, plazo: int):
        self.monto = monto
        self.tasa_anual = tasa_anual
        self.plazo = plazo
        self.tasa_mensual = (tasa_anual / 100) / 12

    def validar(self) -> None:
        """Verifica que los datos sean lógicos para el negocio."""
        if self.monto <= 0:
            raise ValueError("El monto debe ser mayor a 0.")
        if self.plazo <= 0 or self.plazo > 120: # Límite de 10 años
            raise ValueError("El plazo debe ser entre 1 y 120 meses.")
        if self.tasa_anual < 0:
            raise ValueError("La tasa no puede ser negativa.")

    def calcular_tabla(self) -> Dict[str, Union[float, List[Dict]]]:
        """
        Genera la tabla de amortización mes a mes.
        Retorna un diccionario con el resumen y la tabla detallada.
        """
        self.validar() # Si falla, lanza error y se detiene
        
        # Cálculo de la cuota fija
        if self.tasa_mensual > 0:
            cuota = (self.monto * self.tasa_mensual) / (1 - (1 + self.tasa_mensual) ** (-self.plazo))
        else:
            cuota = self.monto / self.plazo

        saldo_restante = self.monto
        tabla_amortizacion = []
        total_interes = 0

        # Generamos el desglose mes a mes (Esto es lo que pide un banco real)
        for mes in range(1, self.plazo + 1):
            interes_mes = saldo_restante * self.tasa_mensual
            capital_mes = cuota - interes_mes
            saldo_restante -= capital_mes
            
            # Acumulamos interés total ganado
            total_interes += interes_mes

            # Guardamos la fila del mes (redondeando a 2 decimales)
            tabla_amortizacion.append({
                "mes": mes,
                "cuota": round(cuota, 2),
                "interes": round(interes_mes, 2),
                "capital": round(capital_mes, 2),
                "saldo": round(max(0, saldo_restante), 2) # Evitamos -0.00
            })

        return {
            "resumen": {
                "monto_solicitado": self.monto,
                "tasa_anual": f"{self.tasa_anual}%",
                "plazo_meses": self.plazo,
                "cuota_promedio": round(cuota, 2),
                "total_a_pagar": round(self.monto + total_interes, 2),
                "interes_total": round(total_interes, 2)
            },
            "tabla_detalle": tabla_amortizacion
        }
Feature: Verificación de fortaleza de contraseñas
  Como usuario del sistema de registro
  Quiero que se valide mi contraseña
  Para saber si es aceptable según las reglas

  # Reglas implementadas:
  # - Si el campo está vacío: "Password required"
  # - Si tiene al menos 8 caracteres, una mayúscula y al menos un número: "Weak password"
  # - En cualquier otro caso: "Invalid password"

  Scenario Outline: Validación de contraseña
    Given que ingreso la contraseña "<password>"
    When valido la contraseña
    Then el resultado debe ser "<resultado>"

    Examples:
      | password  | resultado        |
  |           | Password required |
      | Abcdefg1  | Weak password    |
      | abcdefg1  | Invalid password |
      | Abcdefgh  | Invalid password |
      | Abc1      | Invalid password |

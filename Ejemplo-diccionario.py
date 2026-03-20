empleado = {
    123 : {"Nombre" : "David",
           "Cargo" : "Panadero",
           "Tipo_doc" : "CE"},
    
    456 : {"Nombre" : "Ricardo",
           "cargo" : "Coder",
           "Tipo_doc" : "1233456"}
}

print(empleado.get (456, "no disponible")["Tipo_doc"])
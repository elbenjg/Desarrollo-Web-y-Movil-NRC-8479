workspace "Frío Natural" "Recorrido de las solicitudes en la integración frontend–backend de la Solemne 3, según la implementación real." {

    !identifiers hierarchical

    model {
        visitante = person "Visitante" "Consulta la carta y el contacto sin iniciar sesión."
        cliente = person "Cliente" "Compra, paga y revisa sus pedidos y su cuenta."
        personal = person "Personal" "Admin, dueño, cajero y despacho: inventario, administración, boletas, despacho y reporte."

        proveedorPagos = softwareSystem "Proveedor de pagos" "Webpay, Onepay o transferencia. En este entorno es un doble de prueba (sandbox simulado)." {
            tags "SistemaExterno"
        }
        correo = softwareSystem "Servicio de correo" "Envío del código de verificación y de la boleta. En este entorno es un doble de prueba (bandeja en MongoDB)." {
            tags "SistemaExterno"
        }

        sistema = softwareSystem "Frío Natural" "Venta en local y en línea de la heladería." {
            tags "SistemaEvaluado"

            frontend = container "Frontend responsivo" "Páginas HTML con Bootstrap y JavaScript; llama solo al API Gateway." "nginx 1.29 (contenedor frontend)" {
                tags "Frontend"
            }
            gateway = container "API Gateway" "Única entrada: rutas explícitas S01–S33, CORS, límite de solicitudes, validación de sesión y roles, secretos desde Vault, identificador de correlación." "FastAPI (contenedor gateway)" {
                tags "Gateway"
            }
            vault = container "Vault" "Administrador de secretos en modo desarrollo; el gateway lee solo secret/gateway con un token de solo lectura." "HashiCorp Vault 2.1.1" {
                tags "Seguridad"
            }
            auth = container "Auth Service" "Credenciales, sesiones opacas de 30 minutos, introspección y usuarios con perfiles." "FastAPI" {
                tags "Seguridad"
            }
            graphql = container "GraphQL Gateway" "Agrega orders, inventory, payments y analytics con autorización por recurso y campo y límites de consulta." "Apollo Server" {
                tags "Gateway"
            }
            inventory = container "inventory" "Catálogo, stock y reservas." "FastAPI" {
                tags "Privado"
            }
            orders = container "orders" "Pedidos, estados, boletas y eventos; publica el seguimiento por gRPC con TLS." "FastAPI + gRPC" {
                tags "Privado"
            }
            clients = container "clients" "Registro, perfil, verificación de correo y contacto." "FastAPI" {
                tags "Privado"
            }
            payments = container "payments" "Pagos y avisos firmados del proveedor (HMAC, idempotentes)." "FastAPI" {
                tags "Privado"
            }
            analytics = container "analytics" "Reporte de ventas; consume los eventos de pedidos por gRPC." "FastAPI + gRPC" {
                tags "Analitica"
            }
            mongo = container "MongoDB" "Una base por servicio: fn_auth, fn_inventory, fn_orders, fn_clients, fn_payments, fn_analytics." "MongoDB 8.0" {
                tags "BaseDatos"
            }
        }

        visitante -> sistema.frontend "Consulta la carta y escribe al local" "Navegador"
        cliente -> sistema.frontend "Compra, paga y revisa sus pedidos" "Navegador"
        personal -> sistema.frontend "Administra y opera" "Navegador"
        sistema.frontend -> sistema.gateway "REST y GraphQL con Bearer y X-Correlation-Id; eventos de despacho por SSE" "HTTP/JSON"
        sistema.gateway -> sistema.vault "Lee los secretos internos (caché de 60 s)" "HTTP, token de solo lectura"
        sistema.gateway -> sistema.auth "Login, logout, introspección del token y usuarios" "HTTP/JSON + X-Internal-Secret"
        sistema.gateway -> sistema.inventory "Enruta S01–S06" "HTTP/JSON + X-Internal-Secret"
        sistema.gateway -> sistema.orders "Enruta S18–S24; sigue los eventos de pedidos" "HTTP/JSON y gRPC con TLS"
        sistema.gateway -> sistema.clients "Enruta S09–S17" "HTTP/JSON + X-Internal-Secret"
        sistema.gateway -> sistema.payments "Enruta S26–S28" "HTTP/JSON + X-Internal-Secret"
        sistema.gateway -> sistema.analytics "Enruta S25" "HTTP/JSON + X-Internal-Secret"
        sistema.gateway -> sistema.graphql "Enruta S32 (G01–G03)" "HTTP/GraphQL + X-Internal-Secret"
        sistema.graphql -> sistema.orders "Pedidos autorizados" "HTTP/JSON"
        sistema.graphql -> sistema.inventory "Productos de cada ítem" "HTTP/JSON"
        sistema.graphql -> sistema.payments "Pagos del pedido" "HTTP/JSON"
        sistema.graphql -> sistema.analytics "Ventas por período" "HTTP/JSON"
        sistema.orders -> sistema.inventory "Reserva y libera stock" "HTTP/JSON"
        sistema.orders -> sistema.clients "Envía la boleta al correo del cliente" "HTTP/JSON"
        sistema.payments -> sistema.orders "Marca el pedido pagado" "HTTP/JSON"
        sistema.clients -> sistema.auth "Crea, verifica y deshabilita usuarios" "HTTP/JSON"
        sistema.analytics -> sistema.orders "Sigue los eventos de pedidos" "gRPC con TLS"
        sistema.auth -> sistema.mongo "Usuarios y sesiones (fn_auth)" "MongoDB"
        sistema.inventory -> sistema.mongo "Productos y reservas (fn_inventory)" "MongoDB"
        sistema.orders -> sistema.mongo "Pedidos, boletas y eventos (fn_orders)" "MongoDB"
        sistema.clients -> sistema.mongo "Clientes, bandeja de correo y mensajes (fn_clients)" "MongoDB"
        sistema.payments -> sistema.mongo "Pagos y avisos procesados (fn_payments)" "MongoDB"
        sistema.analytics -> sistema.mongo "Ventas y punto de avance (fn_analytics)" "MongoDB"
        sistema.clients -> correo "Deja los correos en la bandeja de prueba" "Doble de prueba"
        proveedorPagos -> sistema.gateway "Aviso de pago firmado (S28)" "HTTP/JSON + HMAC-SHA256"

        produccionLocal = deploymentEnvironment "Docker_Compose_Local" {
            deploymentNode "Equipo de prueba" "Windows 11 con Docker Desktop (WSL 2); todos los puertos publicados solo en 127.0.0.1." "Estación de trabajo" {
                deploymentNode "Google Chrome" "Navegador de prueba (escritorio 1366 x 768 y emulación móvil 390 x 844)." "Navegador" {
                    containerInstance sistema.frontend
                }
                deploymentNode "Red frio-natural" "Red interna de Docker Compose; los servicios se encuentran por nombre." "Docker Compose" {
                    deploymentNode "gateway" "Puerto 8000" "Contenedor" {
                        containerInstance sistema.gateway
                    }
                    deploymentNode "vault" "Puerto 8200" "Contenedor" {
                        containerInstance sistema.vault
                    }
                    deploymentNode "Servicios privados" "auth 8100, inventory 8001, orders 8002 y 50051 (gRPC), clients 8003, payments 8004, graphql 8005, analytics 8006" "Contenedores" {
                        containerInstance sistema.auth
                        containerInstance sistema.inventory
                        containerInstance sistema.orders
                        containerInstance sistema.clients
                        containerInstance sistema.payments
                        containerInstance sistema.graphql
                        containerInstance sistema.analytics
                    }
                    deploymentNode "mongo" "Puerto 27018 en el equipo" "Contenedor" {
                        containerInstance sistema.mongo
                    }
                }
            }
        }
    }

    views {
        container sistema "Backends_principales" "Los servicios del backend que sostienen la venta y su base de datos." {
            title "Backends principales de Frío Natural"
            include sistema.frontend sistema.gateway sistema.inventory sistema.orders sistema.clients sistema.payments sistema.mongo
            autoLayout lr
        }

        dynamic sistema "Seguridad" "Una solicitud protegida de punta a punta: secretos, sesión, rol y secreto interno." {
            title "Seguridad - Recorrido de una solicitud protegida"
            1: personal -> sistema.frontend "Cambia el stock de un producto"
            2: sistema.frontend -> sistema.gateway "PATCH /products/1/availability con Bearer y X-Correlation-Id"
            3: sistema.gateway -> sistema.vault "Lee secret/gateway con su token de solo lectura"
            4: sistema.gateway -> sistema.auth "Introspección del token: sesión vigente y rol admin"
            5: sistema.gateway -> sistema.inventory "Ruta S05 permitida al rol; envía el secreto interno"
            6: sistema.inventory -> sistema.mongo "Secreto verificado: update_one en fn_inventory"
            autoLayout lr
        }

        systemContext sistema "C1_Contexto" "Actores y dependencias externas." {
            title "C1 - Contexto de Frío Natural"
            include *
            autoLayout lr
        }

        container sistema "C2_Contenedores" "Contenedores y recorrido de las solicitudes." {
            title "C2 - Contenedores de Frío Natural"
            include *
            autoLayout lr
        }

        dynamic sistema "RC1_Compra" "Recorrido crítico RC1: compra completa del cliente." {
            title "RC1 - Compra: carta, pedido, pago y Mis pedidos"
            1: cliente -> sistema.frontend "Abre la carta y arma el carrito"
            2: sistema.frontend -> sistema.gateway "GET /products?available=true (S01)"
            3: sistema.gateway -> sistema.inventory "Consulta el catálogo"
            4: sistema.frontend -> sistema.gateway "POST /orders con Bearer (S18)"
            5: sistema.gateway -> sistema.vault "Lee secretos internos"
            6: sistema.gateway -> sistema.auth "Introspección del token: rol cliente"
            7: sistema.gateway -> sistema.orders "Crea el pedido"
            8: sistema.orders -> sistema.inventory "Reserva el stock"
            9: sistema.frontend -> sistema.gateway "POST /payments (S26)"
            10: sistema.gateway -> sistema.payments "Inicia el pago"
            11: proveedorPagos -> sistema.gateway "Aviso APROBADO firmado (S28)"
            12: sistema.payments -> sistema.orders "Marca el pedido PAGADO"
            13: sistema.frontend -> sistema.gateway "POST /graphql resumenPedido (G01)"
            14: sistema.gateway -> sistema.graphql "Enruta la consulta"
            15: sistema.graphql -> sistema.orders "Pedido propio"
            16: sistema.graphql -> sistema.inventory "Productos"
            17: sistema.graphql -> sistema.payments "Pagos"
            autoLayout lr
        }

        dynamic sistema "RC2_Inventario" "Recorrido crítico RC2: mantención del inventario." {
            title "RC2 - Inventario: cambio de stock"
            1: personal -> sistema.frontend "Cambia stock y disponibilidad"
            2: sistema.frontend -> sistema.gateway "PATCH /products/{id}/availability (S05)"
            3: sistema.gateway -> sistema.auth "Introspección del token: rol admin o dueño"
            4: sistema.gateway -> sistema.inventory "Enruta con su secreto interno"
            5: sistema.inventory -> sistema.mongo "update_one en fn_inventory.products"
            autoLayout lr
        }

        dynamic sistema "RC3_Registro" "Recorrido crítico RC3: registro y perfil del cliente." {
            title "RC3 - Registro, verificación y perfil"
            1: visitante -> sistema.frontend "Completa el registro"
            2: sistema.frontend -> sistema.gateway "POST /clients (S09)"
            3: sistema.gateway -> sistema.clients "Registra al cliente"
            4: sistema.clients -> sistema.auth "Crea el usuario sin verificar"
            5: sistema.clients -> correo "Deja el código de verificación"
            6: sistema.frontend -> sistema.gateway "POST /clients/verify-email (S10)"
            7: sistema.clients -> sistema.auth "Marca el usuario verificado"
            8: sistema.frontend -> sistema.gateway "PUT /clients/me (S12)"
            9: sistema.gateway -> sistema.clients "Actualiza el perfil propio"
            autoLayout lr
        }

        dynamic sistema "F13_Despacho_en_vivo" "Panel de despacho: eventos de pedidos por gRPC convertidos a SSE." {
            title "F13 - Despacho en vivo"
            1: personal -> sistema.frontend "Abre el panel de despacho"
            2: sistema.frontend -> sistema.gateway "GET /dispatch/events (S33) con Last-Event-ID"
            3: sistema.gateway -> sistema.orders "SeguirEventos desde el último seq"
            4: sistema.analytics -> sistema.orders "SeguirEventos para el reporte"
            autoLayout lr
        }

        deployment sistema produccionLocal "Despliegue_Local" "Contenedores de Docker Compose en el equipo de prueba." {
            title "Despliegue de prueba con Docker Compose"
            include *
            autoLayout lr
        }

        styles {
            element "Person" {
                shape person
                background #35231D
                color #FFFFFF
            }
            element "Software System" {
                shape roundedbox
                background #76543C
                color #FFFFFF
            }
            element "SistemaExterno" {
                background #F1EDE7
                color #544633
                stroke #A89D8A
            }
            element "Container" {
                shape roundedbox
                background #F3E9DD
                color #35231D
            }
            element "Frontend" {
                shape webbrowser
                background #C09A72
                color #35231D
            }
            element "Gateway" {
                background #76543C
                color #FFFFFF
            }
            element "Seguridad" {
                background #3F6171
                color #FFFFFF
            }
            element "Privado" {
                background #E8D8C4
                color #35231D
            }
            element "Analitica" {
                background #E7E0F2
                color #453166
            }
            element "BaseDatos" {
                shape cylinder
                background #E5EAF0
                color #243F56
            }
        }
    }
}

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Módulo de Integración con Microsoft Dynamics NAV/Business Central
Soporte para APIs v2.0 y Inventory Visibility APIs
"""

import requests
import json
import base64
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
import logging
import threading
import time

class NavisionConnector:
    """Conector principal para Microsoft Dynamics NAV/Business Central"""
    
    def __init__(self, config: Dict[str, Any]):
        """
        Inicializar conector con configuración
        
        Config example:
        {
            "type": "business_central_online",  # o "business_central_on_premises" o "inventory_visibility"
            "base_url": "https://api.businesscentral.dynamics.com/v2.0/tenant/api/v2.0",
            "authentication": {
                "method": "oauth2",  # o "basic" o "token"
                "client_id": "your_client_id",
                "client_secret": "your_client_secret", 
                "tenant_id": "your_tenant_id",
                "username": "navision_username",
                "password": "web_service_access_key"
            },
            "environment_id": "your_environment_id",  # Para Inventory Visibility
            "company_id": "your_company_id",
            "sync_interval": 300  # segundos
        }
        """
        self.config = config
        self.access_token = None
        self.token_expires_at = None
        self.session = requests.Session()
        
        # Configurar logging
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
        
        # Endpoints de API disponibles
        self.endpoints = {
            "items": "/items",
            "item_categories": "/itemCategories", 
            "locations": "/locations",
            "item_ledger_entries": "/itemLedgerEntries",
            "inventory": "/inventory",
            # Inventory Visibility APIs
            "onhand": "/api/environment/{environmentId}/onhand",
            "onhand_bulk": "/api/environment/{environmentId}/onhand/bulk",
            "onhand_query": "/api/environment/{environmentId}/onhand/indexquery"
        }
    
    def authenticate(self) -> bool:
        """Autenticación según el método configurado"""
        try:
            if self.config["authentication"]["method"] == "oauth2":
                return self._authenticate_oauth2()
            elif self.config["authentication"]["method"] == "basic":
                return self._authenticate_basic()
            elif self.config["authentication"]["method"] == "token":
                return self._authenticate_token()
            else:
                raise ValueError(f"Método de autenticación no soportado: {self.config['authentication']['method']}")
        except Exception as e:
            self.logger.error(f"Error de autenticación: {e}")
            return False
    
    def _authenticate_oauth2(self) -> bool:
        """Autenticación OAuth 2.0 para Business Central Online"""
        auth = self.config["authentication"]
        
        # Obtener token de Microsoft Entra ID
        token_url = f"https://login.microsoftonline.com/{auth['tenant_id']}/oauth2/v2.0/token"
        
        data = {
            "grant_type": "client_credentials",
            "client_id": auth["client_id"],
            "client_secret": auth["client_secret"],
            "scope": "https://api.businesscentral.dynamics.com/.default"
        }
        
        response = requests.post(token_url, data=data)
        
        if response.status_code == 200:
            token_data = response.json()
            self.access_token = token_data["access_token"]
            self.token_expires_at = datetime.now() + timedelta(seconds=token_data["expires_in"] - 300)
            
            # Configurar headers para requests futuros
            self.session.headers.update({
                "Authorization": f"Bearer {self.access_token}",
                "Content-Type": "application/json",
                "Accept": "application/json"
            })
            
            self.logger.info("Autenticación OAuth2 exitosa")
            return True
        else:
            self.logger.error(f"Error en autenticación OAuth2: {response.status_code} - {response.text}")
            return False
    
    def _authenticate_basic(self) -> bool:
        """Autenticación Basic Auth para Business Central On-Premises"""
        auth = self.config["authentication"]
        
        # Crear credenciales base64
        credentials = base64.b64encode(f"{auth['username']}:{auth['password']}".encode()).decode()
        
        self.session.headers.update({
            "Authorization": f"Basic {credentials}",
            "Content-Type": "application/json",
            "Accept": "application/json"
        })
        
        # Verificar conexión
        if self._test_connection():
            self.logger.info("Autenticación Basic Auth exitosa")
            return True
        else:
            self.logger.error("Error en autenticación Basic Auth")
            return False
    
    def _authenticate_token(self) -> bool:
        """Autenticación con token predefinido"""
        auth = self.config["authentication"]
        self.access_token = auth["access_token"]
        
        self.session.headers.update({
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json",
            "Accept": "application/json"
        })
        
        if self._test_connection():
            self.logger.info("Autenticación con token exitosa")
            return True
        else:
            self.logger.error("Error en autenticación con token")
            return False
    
    def _test_connection(self) -> bool:
        """Probar conexión con el servidor"""
        try:
            response = self.session.get(f"{self.config['base_url']}/companies")
            return response.status_code == 200
        except:
            return False
    
    def _ensure_valid_token(self):
        """Asegurar que el token sea válido (para OAuth2)"""
        if (self.config["authentication"]["method"] == "oauth2" and 
            self.access_token and 
            datetime.now() >= self.token_expires_at):
            self.logger.info("Renovando token OAuth2...")
            self.authenticate()
    
    def get_items(self, company_id: Optional[str] = None) -> List[Dict]:
        """Obtener lista de productos desde Navision"""
        self._ensure_valid_token()
        
        if not company_id:
            company_id = self.config.get("company_id")
        
        url = f"{self.config['base_url']}/companies({company_id})/items"
        response = self.session.get(url)
        
        if response.status_code == 200:
            data = response.json()
            return data.get("value", [])
        else:
            self.logger.error(f"Error obteniendo productos: {response.status_code}")
            return []
    
    def get_item_by_number(self, item_number: str, company_id: Optional[str] = None) -> Optional[Dict]:
        """Obtener producto específico por número"""
        self._ensure_valid_token()
        
        if not company_id:
            company_id = self.config.get("company_id")
        
        # Escapar el número de producto para URL
        encoded_number = item_number.replace("'", "''")
        url = f"{self.config['base_url']}/companies({company_id})/items?$filter=number eq '{encoded_number}'"
        
        response = self.session.get(url)
        
        if response.status_code == 200:
            data = response.json()
            items = data.get("value", [])
            return items[0] if items else None
        else:
            self.logger.error(f"Error obteniendo producto {item_number}: {response.status_code}")
            return None
    
    def update_item_inventory(self, item_number: str, new_quantity: float, company_id: Optional[str] = None) -> bool:
        """Actualizar inventario de un producto en Navision"""
        self._ensure_valid_token()
        
        if not company_id:
            company_id = self.config.get("company_id")
        
        # Obtener producto actual
        item = self.get_item_by_number(item_number, company_id)
        if not item:
            self.logger.error(f"Producto {item_number} no encontrado en Navision")
            return False
        
        # Actualizar cantidad
        item_id = item["id"]
        update_data = {
            "inventory": new_quantity
        }
        
        url = f"{self.config['base_url']}/companies({company_id})/items({item_id})"
        response = self.session.patch(url, json=update_data)
        
        if response.status_code == 204:
            self.logger.info(f"Inventario actualizado para {item_number}: {new_quantity}")
            return True
        else:
            self.logger.error(f"Error actualizando inventario: {response.status_code} - {response.text}")
            return False
    
    def create_item(self, item_data: Dict, company_id: Optional[str] = None) -> bool:
        """Crear nuevo producto en Navision"""
        self._ensure_valid_token()
        
        if not company_id:
            company_id = self.config.get("company_id")
        
        url = f"{self.config['base_url']}/companies({company_id})/items"
        
        # Mapear datos del sistema local a formato Navision
        navision_data = self._map_local_to_navision(item_data)
        
        response = self.session.post(url, json=navision_data)
        
        if response.status_code == 201:
            self.logger.info(f"Producto creado en Navision: {item_data.get('numero')}")
            return True
        else:
            self.logger.error(f"Error creando producto: {response.status_code} - {response.text}")
            return False
    
    def get_locations(self, company_id: Optional[str] = None) -> List[Dict]:
        """Obtener ubicaciones desde Navision"""
        self._ensure_valid_token()
        
        if not company_id:
            company_id = self.config.get("company_id")
        
        url = f"{self.config['base_url']}/companies({company_id})/locations"
        response = self.session.get(url)
        
        if response.status_code == 200:
            data = response.json()
            return data.get("value", [])
        else:
            self.logger.error(f"Error obteniendo ubicaciones: {response.status_code}")
            return []
    
    def get_inventory_visibility_onhand(self, product_ids: List[str], environment_id: str) -> Dict:
        """Obtener inventario desde Inventory Visibility APIs"""
        if self.config["authentication"]["method"] != "token":
            self.logger.error("Inventory Visibility requiere autenticación con token")
            return {}
        
        endpoint = self.endpoints["onhand_query"].format(environmentId=environment_id)
        url = f"{self.config['base_url']}{endpoint}"
        
        request_data = {
            "filters": {
                "productId": product_ids
            },
            "returnNegative": True
        }
        
        response = self.session.post(url, json=request_data)
        
        if response.status_code == 200:
            return response.json()
        else:
            self.logger.error(f"Error en Inventory Visibility API: {response.status_code}")
            return {}
    
    def _map_local_to_navision(self, local_data: Dict) -> Dict:
        """Mapear datos del sistema local al formato Navision"""
        return {
            "number": local_data.get("numero", ""),
            "displayName": local_data.get("descripcion", ""),
            "baseUnitOfMeasure": local_data.get("unidad_medida", "UNIDAD"),
            "type": "Inventory",  # Por defecto productos de inventario
            "blocked": False,
            "unitPrice": local_data.get("precio", 0.0),
            "costMethod": "Average",  # Método de coste promedio
            "genProdPostingGroup": "GENERAL",  # Grupo de posting general
            "inventoryPostingGroup": "GENERAL"  # Grupo de posting de inventario
        }
    
    def _map_navision_to_local(self, navision_data: Dict) -> Dict:
        """Mapear datos de Navision al formato del sistema local"""
        return {
            "numero": navision_data.get("number", ""),
            "descripcion": navision_data.get("displayName", ""),
            "unidad_medida": navision_data.get("baseUnitOfMeasure", "UNIDAD"),
            "precio": navision_data.get("unitPrice", 0.0),
            "inventario_actual": navision_data.get("inventory", 0.0),
            "activo": not navision_data.get("blocked", False)
        }

class NavisionSync:
    """Sistema de sincronización bidireccional con Navision"""
    
    def __init__(self, local_db_path: str, navision_config: Dict[str, Any]):
        self.local_db_path = local_db_path
        self.navision = NavisionConnector(navision_config)
        self.sync_thread = None
        self.is_syncing = False
        
    def start_sync(self, sync_interval: int = 300):
        """Iniciar sincronización automática"""
        if not self.navision.authenticate():
            raise Exception("No se pudo autenticar con Navision")
        
        self.is_syncing = True
        self.sync_thread = threading.Thread(target=self._sync_worker, args=(sync_interval,))
        self.sync_thread.daemon = True
        self.sync_thread.start()
        
        print("🔄 Sincronización automática con Navision iniciada")
    
    def stop_sync(self):
        """Detener sincronización automática"""
        self.is_syncing = False
        if self.sync_thread:
            self.sync_thread.join()
        print("⏹️ Sincronización automática detenida")
    
    def _sync_worker(self, interval: int):
        """Worker para sincronización automática"""
        while self.is_syncing:
            try:
                self.sync_inventory_from_navision()
                time.sleep(interval)
            except Exception as e:
                print(f"❌ Error en sincronización automática: {e}")
                time.sleep(60)  # Esperar 1 minuto antes de reintentar
    
    def sync_inventory_from_navision(self) -> Dict[str, int]:
        """Sincronizar inventario desde Navision al sistema local"""
        print("📥 Sincronizando inventario desde Navision...")
        
        try:
            # Obtener productos desde Navision
            navision_items = self.navision.get_items()
            
            # Conexión a base de datos local
            import sqlite3
            conn = sqlite3.connect(self.local_db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            stats = {
                "updated": 0,
                "created": 0,
                "errors": 0
            }
            
            for nav_item in navision_items:
                try:
                    # Mapear datos de Navision
                    local_item = self.navision._map_navision_to_local(nav_item)
                    
                    # Verificar si existe en base de datos local
                    cursor.execute("SELECT id FROM productos WHERE numero = ?", (local_item["numero"],))
                    existing = cursor.fetchone()
                    
                    if existing:
                        # Actualizar producto existente
                        cursor.execute("""
                            UPDATE productos 
                            SET descripcion = ?, precio = ?, inventario_actual = ?, activo = ?
                            WHERE numero = ?
                        """, (
                            local_item["descripcion"],
                            local_item["precio"], 
                            local_item["inventario_actual"],
                            local_item["activo"],
                            local_item["numero"]
                        ))
                        stats["updated"] += 1
                    else:
                        # Crear nuevo producto
                        cursor.execute("""
                            INSERT INTO productos (numero, descripcion, precio, unidad_medida, inventario_actual, activo)
                            VALUES (?, ?, ?, ?, ?, ?)
                        """, (
                            local_item["numero"],
                            local_item["descripcion"],
                            local_item["precio"],
                            local_item["unidad_medida"],
                            local_item["inventario_actual"],
                            local_item["activo"]
                        ))
                        stats["created"] += 1
                        
                except Exception as e:
                    print(f"❌ Error sincronizando producto {nav_item.get('number', 'Unknown')}: {e}")
                    stats["errors"] += 1
            
            conn.commit()
            conn.close()
            
            print(f"✅ Sincronización completada: {stats}")
            return stats
            
        except Exception as e:
            print(f"❌ Error general en sincronización: {e}")
            return {"error": str(e)}
    
    def sync_local_to_navision(self, product_number: str) -> bool:
        """Sincronizar un producto específico desde sistema local a Navision"""
        try:
            # Obtener producto desde base de datos local
            import sqlite3
            conn = sqlite3.connect(self.local_db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute("SELECT * FROM productos WHERE numero = ?", (product_number,))
            local_product = cursor.fetchone()
            conn.close()
            
            if not local_product:
                print(f"❌ Producto {product_number} no encontrado en sistema local")
                return False
            
            # Convertir a diccionario
            product_data = dict(local_product)
            
            # Verificar si existe en Navision
            nav_item = self.navision.get_item_by_number(product_number)
            
            if nav_item:
                # Actualizar en Navision
                success = self.navision.update_item_inventory(
                    product_number, 
                    product_data["inventario_actual"]
                )
                if success:
                    print(f"✅ Producto {product_number} actualizado en Navision")
                return success
            else:
                # Crear en Navision
                success = self.navision.create_item(product_data)
                if success:
                    print(f"✅ Producto {product_number} creado en Navision")
                return success
                
        except Exception as e:
            print(f"❌ Error sincronizando {product_number} a Navision: {e}")
            return False
    
    def get_sync_status(self) -> Dict:
        """Obtener estado de la sincronización"""
        return {
            "is_running": self.is_syncing,
            "navision_connected": self.navision.access_token is not None,
            "last_sync": getattr(self, "last_sync_time", "Nunca")
        }

def crear_configuracion_navision() -> Dict[str, Any]:
    """Crear configuración interactiva para Navision"""
    print("🔧 Configuración de Integración con Navision")
    print("=" * 50)
    
    print("\nTipos de integración disponibles:")
    print("1. Business Central Online (Cloud)")
    print("2. Business Central On-Premises") 
    print("3. Inventory Visibility APIs")
    
    tipo = input("\nSeleccionar tipo (1-3): ").strip()
    
    config = {
        "type": "",
        "base_url": "",
        "authentication": {},
        "sync_interval": 300
    }
    
    if tipo == "1":
        config["type"] = "business_central_online"
        config["base_url"] = input("URL base (ej: https://api.businesscentral.dynamics.com/v2.0/tenant/api/v2.0): ").strip()
        config["authentication"] = {
            "method": "oauth2",
            "client_id": input("Client ID: ").strip(),
            "client_secret": input("Client Secret: ").strip(),
            "tenant_id": input("Tenant ID: ").strip()
        }
        
    elif tipo == "2":
        config["type"] = "business_central_on_premises"
        config["base_url"] = input("URL base (ej: https://nav.servidor.com:7048/bc/api/v2.0): ").strip()
        config["authentication"] = {
            "method": "basic",
            "username": input("Usuario Navision: ").strip(),
            "password": input("Web Service Access Key: ").strip()
        }
        
    elif tipo == "3":
        config["type"] = "inventory_visibility"
        config["base_url"] = input("URL base de Inventory Visibility: ").strip()
        config["environment_id"] = input("Environment ID: ").strip()
        config["authentication"] = {
            "method": "token",
            "access_token": input("Access Token: ").strip()
        }
    
    # Configuraciones comunes
    config["company_id"] = input("\nCompany ID (opcional, leave blank if unknown): ").strip() or None
    
    return config

if __name__ == "__main__":
    # Ejemplo de uso
    print("🚀 Sistema de Integración con Navision")
    
    try:
        # Crear configuración
        config = crear_configuracion_navision()
        
        # Inicializar conector
        navision = NavisionConnector(config)
        
        # Probar autenticación
        if navision.authenticate():
            print("✅ Conexión exitosa con Navision")
            
            # Obtener productos de prueba
            items = navision.get_items()
            print(f"📦 Productos encontrados: {len(items)}")
            
            for item in items[:3]:  # Mostrar primeros 3
                print(f"  - {item.get('number')}: {item.get('displayName')}")
                
        else:
            print("❌ Error de conexión con Navision")
            
    except Exception as e:
        print(f"❌ Error: {e}")
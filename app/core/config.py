# Cette classe sera responsable de :
# - charger les variables de .env ;
# - centraliser la configuration de l’application ;
# - exposer les paramètres PostgreSQL ;
# - construire une URL de connexion SQLAlchemy sans concaténation manuelle des identifiants.

# Pourquoi ces choix ?
# - BaseSettings charge automatiquement les variables d'environnement.
# - SecretStr évite d'exposer accidentellement le mot de passe lors de l'affichage de la configuration.
# - URL.create() construit correctement l'URL, même si le mot de passe contient des caractères spéciaux.
# - postgresql+psycopg indique à SQLAlchemy d'utiliser le pilote Psycopg 3.

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy.engine import URL
from pathlib import Path


class Settings(BaseSettings):
	# Application
	app_name: str = "Data Quality Monitor API"
	app_env: str = "development"
	storage_root: Path = Path("storage/datasets")
	app_debug: bool = True

	# PostgreSQL
	db_host: str = "localhost"
	db_port: int = 5432
	db_name: str
	db_user: str
	db_password: SecretStr

	model_config = SettingsConfigDict(
		env_file=".env",
		env_file_encoding="utf-8",
		extra="ignore",
	)

	@property
	def database_url(self) -> URL:
		return URL.create(
			drivername="postgresql+psycopg",
			username=self.db_user,
			password=self.db_password.get_secret_value(),
			host=self.db_host,
			port=self.db_port,
			database=self.db_name,
		)


settings = Settings()

from database import DatabaseConfig, DatabaseConnection
from migrations import MigrationManager
from repository import AccountRepository
from service import AccountService
from fastapi import FastAPI, HTTPException
from account import Account

# Initialize
## DB config
db_config = DatabaseConfig(
    'bankdb',
    'postgres',
    '192.168.127.172',
    '123Secret_a',
    5432
)
db_connection = DatabaseConnection(db_config)
## Migrations
migration_manager = MigrationManager(db_config)
migration_manager.create_tables()
# Repository and Service
repository = AccountRepository(db_connection)
service = AccountService(repository)

app = FastAPI(
    title="Bank API"
)


@app.get("/")
async def root():
    return {"message": "Welcome to the Bank API"}


@app.get("/accounts")
async def get_accounts():
    try:
        return service.get_all()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving accounts: {str(e)}")


@app.post("/accounts")
async def create_account(account_data: dict):
    try:
        # Validation
        required_fields = ["account_number", "balance", "account_holder"]
        for field in required_fields:
            if field not in account_data:
                raise HTTPException(status_code=400, detail=f"Missing required field {field}")

        account = Account(
            account_number=account_data['account_number'],
            balance=account_data['balance'],
            account_holder=account_data['account_holder']
        )

        created_account = service.create_account(account)
        return created_account

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating account: {str(e)}")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8080)


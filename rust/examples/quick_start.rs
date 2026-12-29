use crawlora_collectr::{Client, CollectrFiltersParams, ModelCollectrFiltersResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .collectr
        .filters(CollectrFiltersParams {
            ..Default::default()
        })
        .await?;
    let data: ModelCollectrFiltersResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}

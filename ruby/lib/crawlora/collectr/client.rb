require "json"
require "net/http"
require "uri"

module Crawlora
  module Collectr
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"collectr-filters": {"bodyParam": null, "bodyRequired": false, "id": "collectr-filters", "method": "GET", "params": [{"description": "Which list; defaults to categories", "enum": ["categories", "filters", "sorts", "grades", "currencies"], "in": "query", "name": "kind", "type": "string"}], "path": "/collectr/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["categories", "filters", "sorts", "grades", "currencies"], "in": "query", "name": "kind", "type": "string"}], "security": ["ApiKeyAuth"]}, "collectr-product": {"bodyParam": null, "bodyRequired": false, "id": "collectr-product", "method": "GET", "params": [{"description": "Collectr product id from /collectr/search", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 714372}], "path": "/collectr/product", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "collectr-search": {"bodyParam": null, "bodyRequired": false, "id": "collectr-search", "method": "GET", "params": [{"description": "Search text, up to 100 characters", "in": "query", "name": "q", "type": "string", "x-example": "charizard"}, {"description": "Game or category id from /collectr/filters (kind categories), for example 3 Pokemon, 1 Magic: The Gathering, 2 YuGiOh, 68 One Piece", "in": "query", "name": "category", "type": "integer", "x-example": 3}, {"description": "Cards only or sealed products only", "enum": ["cards", "sealed"], "in": "query", "name": "type", "type": "string"}, {"description": "Printing language", "enum": ["en", "jp", "cn"], "in": "query", "name": "language", "type": "string"}, {"description": "Set id from /collectr/sets", "in": "query", "name": "set_id", "type": "integer", "x-example": 24837}, {"description": "Minimum market price in US dollars, inclusive", "in": "query", "name": "min_value", "type": "number", "x-example": 10}, {"description": "Maximum market price in US dollars, inclusive", "in": "query", "name": "max_value", "type": "number", "x-example": 500}, {"description": "Sort field; without it Collectr uses its relevance order", "enum": ["price", "priceChange", "cardNumber", "productName", "dateAdded", "percentChange", "trendingToday"], "in": "query", "name": "sort", "type": "string"}, {"description": "Sort direction, needs sort; defaults to asc", "enum": ["asc", "desc"], "in": "query", "name": "order", "type": "string"}, {"description": "Results to skip; the page size is fixed at 30 and Collectr pages at most 510 results per query", "in": "query", "name": "offset", "type": "integer", "x-example": 0}, {"description": "One row per product with every printing in variants, instead of one row per printing", "in": "query", "name": "stacked", "type": "boolean", "x-example": false}], "path": "/collectr/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "category", "type": "integer"}, {"enum": ["cards", "sealed"], "in": "query", "name": "type", "type": "string"}, {"enum": ["en", "jp", "cn"], "in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "set_id", "type": "integer"}, {"in": "query", "name": "min_value", "type": "number"}, {"in": "query", "name": "max_value", "type": "number"}, {"enum": ["price", "priceChange", "cardNumber", "productName", "dateAdded", "percentChange", "trendingToday"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "order", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "stacked", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "collectr-set-analytics": {"bodyParam": null, "bodyRequired": false, "id": "collectr-set-analytics", "method": "GET", "params": [{"description": "Set id from /collectr/sets", "in": "query", "name": "set_id", "required": true, "type": "integer", "x-example": 24837}], "path": "/collectr/set-analytics", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "set_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "collectr-sets": {"bodyParam": null, "bodyRequired": false, "id": "collectr-sets", "method": "GET", "params": [{"description": "Game id from /collectr/filters (kind categories), for example 3 Pokemon", "in": "query", "name": "category", "required": true, "type": "integer", "x-example": 3}, {"description": "Set language; dex is Pokemon only. Defaults to en", "enum": ["en", "jp", "cn", "dex"], "in": "query", "name": "language", "type": "string"}], "path": "/collectr/sets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "required": true, "type": "integer"}, {"enum": ["en", "jp", "cn", "dex"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "collectr-showcase": {"bodyParam": null, "bodyRequired": false, "id": "collectr-showcase", "method": "GET", "params": [{"description": "Showcase handle (with or without @) or reference id from /collectr/showcases", "in": "query", "name": "profile", "required": true, "type": "string", "x-example": "aokiscardhouse"}, {"description": "Search the holdings by name", "in": "query", "name": "q", "type": "string", "x-example": "charizard"}, {"description": "Game ids from /collectr/showcase-categories, comma separated; holdings of any of them are kept", "in": "query", "name": "category", "type": "string", "x-example": "3,1"}, {"description": "Product type", "enum": ["cards", "sealed"], "in": "query", "name": "type", "type": "string"}, {"description": "Card language", "enum": ["en", "jp", "cn"], "in": "query", "name": "language", "type": "string"}, {"description": "Graded or ungraded holdings", "enum": ["graded", "ungraded"], "in": "query", "name": "grading", "type": "string"}, {"description": "Only products on the showcase owner's watchlist", "in": "query", "name": "watchlist", "type": "boolean", "x-example": false}, {"description": "Lowest market price in US dollars", "in": "query", "name": "min_value", "type": "number", "x-example": 100}, {"description": "Highest market price in US dollars", "in": "query", "name": "max_value", "type": "number", "x-example": 1000}, {"description": "Collection id from the showcase's collections list", "in": "query", "name": "collection", "type": "string", "x-example": "b0a869d0-132e-4f3e-aede-cda0eab17ee3"}, {"description": "Holdings to skip; the page size is fixed at 30", "in": "query", "name": "offset", "type": "integer", "x-example": 0}, {"description": "One row per product instead of one per printing", "in": "query", "name": "stacked", "type": "boolean", "x-example": false}], "path": "/collectr/showcase", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "profile", "required": true, "type": "string"}, {"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"enum": ["cards", "sealed"], "in": "query", "name": "type", "type": "string"}, {"enum": ["en", "jp", "cn"], "in": "query", "name": "language", "type": "string"}, {"enum": ["graded", "ungraded"], "in": "query", "name": "grading", "type": "string"}, {"in": "query", "name": "watchlist", "type": "boolean"}, {"in": "query", "name": "min_value", "type": "number"}, {"in": "query", "name": "max_value", "type": "number"}, {"in": "query", "name": "collection", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "stacked", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "collectr-showcase-banners": {"bodyParam": null, "bodyRequired": false, "id": "collectr-showcase-banners", "method": "GET", "params": [], "path": "/collectr/showcase-banners", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "collectr-showcase-categories": {"bodyParam": null, "bodyRequired": false, "id": "collectr-showcase-categories", "method": "GET", "params": [], "path": "/collectr/showcase-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "collectr-showcases": {"bodyParam": null, "bodyRequired": false, "id": "collectr-showcases", "method": "GET", "params": [{"description": "Showcases to ask for, 1 to 500; default 30", "in": "query", "name": "limit", "type": "integer", "x-example": 30}, {"description": "Showcases to skip from the start of the ranking", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/collectr/showcases", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "collectr-suggest": {"bodyParam": null, "bodyRequired": false, "id": "collectr-suggest", "method": "GET", "params": [{"description": "Text typed so far, up to 100 characters", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "pika"}, {"description": "Limit the suggestions to one set id from /collectr/sets", "in": "query", "name": "set_id", "type": "integer", "x-example": 24837}], "path": "/collectr/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "set_id", "type": "integer"}], "security": ["ApiKeyAuth"]}, "collectr-trending": {"bodyParam": null, "bodyRequired": false, "id": "collectr-trending", "method": "GET", "params": [], "path": "/collectr/trending", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["collectr-filters", "collectr-product", "collectr-search", "collectr-set-analytics", "collectr-sets", "collectr-showcase", "collectr-showcase-banners", "collectr-showcase-categories", "collectr-showcases", "collectr-suggest", "collectr-trending"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-collectr-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('collectr-filters', params, response_type: response_type)
      end
      define_method('product') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('collectr-product', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('collectr-search', params, response_type: response_type)
      end
      define_method('set_analytics') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('collectr-set-analytics', params, response_type: response_type)
      end
      define_method('sets') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('collectr-sets', params, response_type: response_type)
      end
      define_method('showcase') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('collectr-showcase', params, response_type: response_type)
      end
      define_method('showcase_banners') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('collectr-showcase-banners', params, response_type: response_type)
      end
      define_method('showcase_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('collectr-showcase-categories', params, response_type: response_type)
      end
      define_method('showcases') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('collectr-showcases', params, response_type: response_type)
      end
      define_method('suggest') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('collectr-suggest', params, response_type: response_type)
      end
      define_method('trending') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('collectr-trending', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
